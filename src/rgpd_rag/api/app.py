"""HTTP API (FastAPI) and the minimal web UI.

`create_app()` builds the application; `rgpd-rag serve` runs it in uvicorn's factory mode. At
startup it opens the database pool and loads the models (`services.py`); every request gets
them through `Depends(get_services)`, which the tests override with fakes.
"""

from __future__ import annotations

import asyncio
import json
import logging
import threading
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager, suppress
from importlib.metadata import version
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Query, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from rgpd_rag.answering.pipeline import respond
from rgpd_rag.api.limits import TOO_MANY_SEARCHES, QuestionGate, Refused, search_limiter
from rgpd_rag.api.schemas import (
    AskRequest,
    AskResponse,
    ErrorResponse,
    HealthResponse,
    SearchArticle,
    SearchResponse,
)
from rgpd_rag.api.security import BodySizeLimit, SecurityHeaders
from rgpd_rag.config import RetrievalMode, Settings, get_settings
from rgpd_rag.errors import (
    ConfigError,
    DatabaseError,
    ModelTimeout,
    ModelUnavailable,
    RagError,
    RateLimited,
)
from rgpd_rag.llm.providers import model_name
from rgpd_rag.services import Services, check_index, open_services
from rgpd_rag.text import ALLOWED_TEXT

STATIC = Path(__file__).parent / "static"
log = logging.getLogger(__name__)

# What the user sees when something fails. The real cause (which can include internal URLs or
# the model server's own error text) goes to the server log only. Formal "usted", like the UI.
PUBLIC_ERRORS = {
    429: "Hay demasiadas peticiones al modelo. Inténtelo de nuevo en unos segundos.",
    503: "El servicio de respuestas no está disponible ahora mismo.",
    504: "El modelo ha tardado demasiado en responder. Inténtelo de nuevo.",
}
DEFAULT_ERROR = "No se ha podido generar la respuesta. Inténtelo de nuevo."
ERROR_RESPONSES: dict[int | str, dict] = {
    status: {"model": ErrorResponse, "description": description}
    for status, description in [
        (429, "Too many questions from this address, or the model's API is rate limiting."),
        (502, "The model failed."),
        (
            503,
            "Busy, daily usage limit reached, or the model or the database is unavailable.",
        ),
        (504, "The model didn't answer in time."),
    ]
}


class _NoQueryStrings(logging.Filter):
    """Drops query strings from the access log: `/api/search?q=...` carries what people type."""

    def filter(self, record: logging.LogRecord) -> bool:
        args = record.args
        if isinstance(args, tuple) and len(args) >= 3 and isinstance(args[2], str):
            record.args = (*args[:2], args[2].split("?", 1)[0], *args[3:])
        return True


def _hide_query_strings() -> None:
    access = logging.getLogger("uvicorn.access")
    if not any(isinstance(f, _NoQueryStrings) for f in access.filters):
        access.addFilter(_NoQueryStrings())


def client_ip(request: Request) -> str:
    """The address the per-IP limits key on.

    By default it's the real connection peer, so `X-Forwarded-For` can't be used to appear as a
    different client. The header is read only when the peer is a configured reverse proxy
    (FORWARDED_ALLOW_IPS): then the rightmost address that isn't itself a trusted proxy is the
    visitor. A direct client's forged header is ignored, because its peer isn't trusted.
    """
    peer = request.client.host if request.client else "unknown"
    trusted = request.app.state.trusted_proxies
    if trusted and peer in trusted:
        for hop in reversed(request.headers.get("x-forwarded-for", "").split(",")):
            hop = hop.strip()
            if hop and hop not in trusted:
                return hop
    return peer


def http_status(error: RagError) -> int:
    """The HTTP status for each kind of error (errors.py); 502 for any other model failure."""
    if isinstance(error, RateLimited):
        return 429
    if isinstance(error, ModelTimeout):
        return 504
    if isinstance(error, ModelUnavailable | ConfigError | DatabaseError):
        return 503
    return 502


class _Cancelled(Exception):
    """The client closed the stream: stop the pipeline at its next step."""


def _sse(event: dict) -> str:
    return f"event: {event['event']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n"


def get_services(request: Request) -> Services:
    return request.app.state.services


ServicesDep = Annotated[Services, Depends(get_services)]


def create_app(settings: Settings | None = None, services: Services | None = None) -> FastAPI:
    """The application. With `services`, it uses them instead of opening its own (tests)."""
    if settings is None:
        settings = services.settings if services else get_settings()

    gate = QuestionGate(settings)
    searches = search_limiter(settings)
    _hide_query_strings()

    def meter(opened: Services) -> None:
        """Every model response adds its tokens to the daily budget."""
        with suppress(AttributeError):  # test doubles may not take the attribute
            opened.generator.on_usage = gate.budget.add

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        if services is not None:  # given by the caller, who opens and closes them
            yield
            return
        opened = await run_in_threadpool(open_services, settings, True)
        try:
            meter(opened)  # also fails at startup if the model isn't configured
            app.state.services = opened
            yield
        finally:
            opened.close()

    docs = settings.api_docs
    app = FastAPI(
        title="RGPD RAG",
        description="Questions about the GDPR and Spain's LOPDGDD, citing the exact paragraph.",
        version=version("rgpd-rag"),
        lifespan=lifespan,
        # Off unless API_DOCS=1: they map the whole API, and /docs loads Swagger UI from a CDN.
        docs_url="/docs" if docs else None,
        redoc_url="/redoc" if docs else None,
        openapi_url="/openapi.json" if docs else None,
    )
    app.state.gate = gate
    app.state.trusted_proxies = frozenset(settings.trusted_proxies)
    if services is not None:
        app.state.services = services
        meter(services)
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

    @app.exception_handler(Refused)
    async def refused(request: Request, exc: Refused) -> JSONResponse:
        log.info("%s %s refused (%s): %s", request.method, request.url.path, exc.status, exc)
        return JSONResponse(
            {"detail": exc.detail}, exc.status, headers={"Retry-After": str(exc.retry_after)}
        )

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

    # Fonts and other static files. Served by the app itself: no third-party CDN sees visitors.
    app.mount("/static", StaticFiles(directory=STATIC), name="static")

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

    @app.get("/api/search", responses={429: {"model": ErrorResponse}})
    def search(
        request: Request,
        services: ServicesDep,
        q: Annotated[str, Query(min_length=3, max_length=500, pattern=ALLOWED_TEXT)],
        k: Annotated[int, Query(ge=1, le=20)] = 6,
        mode: RetrievalMode | None = None,
    ) -> SearchResponse:
        """Retrieval only, no LLM: shows why a question returns what it returns."""
        ip = client_ip(request)
        if wait := searches.wait(ip):
            raise Refused(429, TOO_MANY_SEARCHES, wait)
        searches.record(ip)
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
    def ask(request: Request, body: AskRequest, services: ServicesDep) -> AskResponse:
        """Answers with citations; runs the pre-check and, if needed, the search agent."""
        s = services.settings
        gate.enter(client_ip(request))
        try:
            response = respond(
                body.question,
                services.library(),
                services.generator,
                k=body.k or s.top_k,
                check=s.context_check,
                agent=s.agent,
                max_steps=s.agent_max_steps,
            )
        finally:
            gate.leave()
        return AskResponse.of(response)

    @app.post(
        "/api/ask/stream",
        response_class=StreamingResponse,
        responses={
            200: {"content": {"text/event-stream": {}}, "description": STREAM_DOC},
            429: {"model": ErrorResponse},
            503: {"model": ErrorResponse},
        },
    )
    async def ask_stream(
        request: Request, body: AskRequest, services: ServicesDep
    ) -> StreamingResponse:
        """Like /api/ask, as Server-Sent Events: each step as it happens, then the result."""
        s = services.settings
        gate.enter(client_ip(request))  # before streaming: a refusal is a plain 429/503
        loop = asyncio.get_running_loop()
        events: asyncio.Queue[dict | None] = asyncio.Queue()
        cancelled = threading.Event()

        def put(event: dict | None) -> None:
            loop.call_soon_threadsafe(events.put_nowait, event)

        def on_event(event: dict) -> None:
            if cancelled.is_set():
                raise _Cancelled
            put(event)

        def work() -> None:
            try:
                response = respond(
                    body.question,
                    services.library(),
                    services.generator,
                    k=body.k or s.top_k,
                    check=s.context_check,
                    agent=s.agent,
                    max_steps=s.agent_max_steps,
                    on_event=on_event,
                )
                put({"event": "result", "data": AskResponse.of(response).model_dump()})
            except _Cancelled:
                log.info("Question cancelled by the client")
            except RagError as e:
                status = http_status(e)
                log.warning("Streamed answer failed (%s, %s): %s", status, type(e).__name__, e)
                put(
                    {
                        "event": "error",
                        "status": status,
                        "detail": PUBLIC_ERRORS.get(status, DEFAULT_ERROR),
                    }
                )
            except Exception:
                log.exception("Streamed answer failed")
                put({"event": "error", "status": 500, "detail": "Error interno del servidor."})
            finally:
                gate.leave()  # when the work ends, not when the client leaves
                put(None)

        # The pipeline blocks (model calls), so it runs in the default thread pool.
        loop.run_in_executor(None, work)

        async def stream() -> AsyncIterator[str]:
            try:
                while (event := await events.get()) is not None:
                    yield _sse(event)
            finally:  # also when the client disconnects: stop the work at its next step
                cancelled.set()

        return StreamingResponse(
            stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"},
        )

    return app


STREAM_DOC = """Server-Sent Events, in order:

- `stage`: `{"stage": "search" | "check" | "agent" | "answer", "state": "running"}`, then the
  same stage with `"state": "done"` (or `"discarded"` for an answer that cited only recitals)
  and `"ms"`, plus `found` (search), `sufficient` (check) or `rule` (agent).
- `agent_step`: `{"tool", "args", "result"}` for each step of the search agent.
- `result`: `{"data": <the same body as /api/ask>}`, last.
- `error`: `{"status", "detail"}`, last, instead of `result`.
"""
