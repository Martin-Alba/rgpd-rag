"""HTTP API (FastAPI) and the minimal web UI.

`create_app()` builds the application; `rgpd-rag serve` runs it in uvicorn's factory mode. At
startup it opens the database pool and loads the models (`services.py`); every request gets
them through `Depends(get_services)`, which the tests override with fakes.
"""

from __future__ import annotations

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from importlib.metadata import version
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Query, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .config import RetrievalMode, Settings, get_settings
from .errors import (
    ConfigError,
    DatabaseError,
    ModelTimeout,
    ModelUnavailable,
    RagError,
    RateLimited,
)
from .pipeline import respond
from .providers import model_name
from .schemas import (
    AskRequest,
    AskResponse,
    ErrorResponse,
    HealthResponse,
    SearchArticle,
    SearchResponse,
)
from .security import BodySizeLimit, SecurityHeaders
from .services import Services, check_index, open_services
from .text import ALLOWED_TEXT

STATIC = Path(__file__).parent / "static"
log = logging.getLogger(__name__)

# What the user sees when something fails. The real cause (which can include internal URLs or
# the model server's own error text) goes to the server log only.
PUBLIC_ERRORS = {
    429: "Hay demasiadas peticiones al modelo. Inténtalo de nuevo en unos segundos.",
    503: "El servicio de respuestas no está disponible ahora mismo.",
    504: "El modelo ha tardado demasiado en responder. Inténtalo de nuevo.",
}
DEFAULT_ERROR = "No se ha podido generar la respuesta. Inténtalo de nuevo."
ERROR_RESPONSES: dict[int | str, dict] = {
    status: {"model": ErrorResponse, "description": description}
    for status, description in [
        (429, "The model's server or API is rate limiting."),
        (502, "The model failed."),
        (503, "The model or the database is unavailable, or the configuration is incomplete."),
        (504, "The model didn't answer in time."),
    ]
}


def http_status(error: RagError) -> int:
    """The HTTP status for each kind of error (errors.py); 502 for any other model failure."""
    if isinstance(error, RateLimited):
        return 429
    if isinstance(error, ModelTimeout):
        return 504
    if isinstance(error, ModelUnavailable | ConfigError | DatabaseError):
        return 503
    return 502


def get_services(request: Request) -> Services:
    return request.app.state.services


ServicesDep = Annotated[Services, Depends(get_services)]


def create_app(settings: Settings | None = None, services: Services | None = None) -> FastAPI:
    """The application. With `services`, it uses them instead of opening its own (tests)."""
    if settings is None:
        settings = services.settings if services else get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        if services is not None:  # given by the caller, who opens and closes them
            yield
            return
        opened = await run_in_threadpool(open_services, settings, True)
        try:
            _ = opened.generator  # fail at startup if the model isn't configured
            app.state.services = opened
            yield
        finally:
            opened.close()

    app = FastAPI(
        title="RGPD RAG",
        description="Questions about the GDPR and Spain's LOPDGDD, citing the exact paragraph.",
        version=version("rgpd-rag"),
        lifespan=lifespan,
    )
    if services is not None:
        app.state.services = services
    # The last one added runs first: headers on every response (errors included), then the
    # Host check (before reading the body), then the body size limit.
    app.add_middleware(BodySizeLimit)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=list(settings.allowed_hosts))
    app.add_middleware(SecurityHeaders, page=STATIC / "index.html")

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
        """Like FastAPI's default 422, but without echoing the input back."""
        errors = [
            {"loc": list(e.get("loc", ())), "msg": e.get("msg", ""), "type": e.get("type", "")}
            for e in exc.errors()
        ]
        return JSONResponse({"detail": "La petición no es válida.", "errors": errors}, 422)

    @app.exception_handler(RagError)
    async def rag_error(request: Request, exc: RagError) -> JSONResponse:
        status = http_status(exc)
        name = type(exc).__name__
        log.warning(
            "%s %s failed (%s, %s): %s", request.method, request.url.path, status, name, exc
        )
        return JSONResponse({"detail": PUBLIC_ERRORS.get(status, DEFAULT_ERROR)}, status)

    @app.get("/", include_in_schema=False)
    def index() -> FileResponse:
        return FileResponse(STATIC / "index.html")

    @app.get(
        "/api/health", response_model=HealthResponse, responses={503: {"model": HealthResponse}}
    )
    def health(services: ServicesDep) -> HealthResponse | JSONResponse:
        """Configuration, and whether the database is reachable and indexed."""
        s = services.settings
        health = HealthResponse(
            ok=True,
            embedding_model=s.embedding_model,
            llm_provider=s.llm_provider,
            llm_model=model_name(s),
            retrieval_mode=s.retrieval_mode,
            context_check=s.context_check,
            agent=s.agent,
        )
        try:
            check_index(services.database, s.embedding_model)
        except DatabaseError as e:
            health.ok, health.embedding_model, health.error = False, None, str(e)
            return JSONResponse(health.model_dump(), 503)
        return health

    @app.get("/api/search")
    def search(
        services: ServicesDep,
        q: Annotated[str, Query(min_length=3, max_length=500, pattern=ALLOWED_TEXT)],
        k: Annotated[int, Query(ge=1, le=20)] = 6,
        mode: RetrievalMode | None = None,
    ) -> SearchResponse:
        """Retrieval only, no LLM: shows why a question returns what it returns."""
        result = services.retriever.retrieve(q, k, mode or services.settings.retrieval_mode)
        return SearchResponse(
            mode=result.mode,
            articles=[
                SearchArticle(id=a.id, title=a.title, context=a.context) for a in result.articles
            ],
            referenced=result.referenced,
            dense=result.dense[:k],
            keyword=result.keyword[:k],
            timings_ms={key: round(v, 1) for key, v in result.timings_ms.items()},
        )

    @app.post("/api/ask", responses=ERROR_RESPONSES)
    def ask(body: AskRequest, services: ServicesDep) -> AskResponse:
        """Answers with citations; runs the pre-check and, if needed, the search agent."""
        s = services.settings
        response = respond(
            body.question,
            services.library(),
            services.generator,
            k=body.k or s.top_k,
            check=s.context_check,
            agent=s.agent,
            max_steps=s.agent_max_steps,
        )
        return AskResponse.of(response)

    return app
