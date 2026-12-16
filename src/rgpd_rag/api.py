"""HTTP API (FastAPI) and the minimal web UI."""

from __future__ import annotations

import logging
from functools import lru_cache
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from . import db
from .config import get_settings
from .embeddings import Embedder
from .generation import GenerationError
from .library import Library
from .pipeline import respond
from .providers import Generator, make_generator, model_name
from .reranking import Reranker
from .retrieval import Retriever
from .security import ALLOWED_TEXT, BodySizeLimit, SecurityHeaders

STATIC = Path(__file__).parent / "static"
log = logging.getLogger(__name__)

app = FastAPI(
    title="RGPD RAG",
    description="Questions about the GDPR and Spain's LOPDGDD, citing the exact article.",
    version="0.1.0",
)
# The last one added runs first: headers on every response (errors included), then the Host
# check (before reading the body), then the body size limit.
app.add_middleware(BodySizeLimit)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=get_settings().allowed_hosts)
app.add_middleware(SecurityHeaders, page=STATIC / "index.html")

# What the user sees when generation fails. The real cause (which can include internal URLs
# or the model server's own error text) goes to the server log only.
PUBLIC_ERRORS = {
    429: "Hay demasiadas peticiones al modelo. Inténtalo de nuevo en unos segundos.",
    503: "El servicio de respuestas no está disponible ahora mismo.",
    504: "El modelo ha tardado demasiado en responder. Inténtalo de nuevo.",
}
DEFAULT_ERROR = "No se ha podido generar la respuesta. Inténtalo de nuevo."


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Like FastAPI's default 422, but without echoing the input back."""
    errors = [
        {"loc": list(e.get("loc", ())), "msg": e.get("msg", ""), "type": e.get("type", "")}
        for e in exc.errors()
    ]
    return JSONResponse({"detail": "La petición no es válida.", "errors": errors}, status_code=422)


@lru_cache(maxsize=1)
def _embedder() -> Embedder:
    return Embedder(get_settings().embedding_model)


@lru_cache(maxsize=1)
def _reranker() -> Reranker | None:
    name = get_settings().reranker_model
    return Reranker(name) if name else None


def _retriever(conn) -> Retriever:
    return Retriever(conn, _embedder(), _reranker())


@lru_cache(maxsize=1)
def _generator() -> Generator:
    return make_generator(get_settings())


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500, pattern=ALLOWED_TEXT)
    k: int = Field(default=6, ge=1, le=12)


def _source(article) -> dict:
    return {
        "id": article.id,
        "title": article.title,
        "context": article.context,
        "url": article.url,
        "paragraphs": article.paragraphs,
    }


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


@app.get("/api/health")
def health() -> dict:
    settings = get_settings()
    with db.connect(settings.database_url) as conn:
        model = db.indexed_model(conn)
    return {
        "ok": model is not None,
        "embedding_model": model,
        "llm_provider": settings.llm_provider,
        "llm_model": model_name(settings),
        "retrieval_mode": settings.retrieval_mode,
        "context_check": settings.context_check,
        "agent": settings.agent,
    }


@app.get("/api/search")
def search(
    q: str = Query(min_length=3, max_length=500, pattern=ALLOWED_TEXT),
    k: int = Query(default=6, ge=1, le=20),
    mode: Literal["keyword", "dense", "hybrid", "rerank"] | None = None,
) -> dict:
    """Retrieval only, no LLM: shows why a question returns what it returns."""
    with db.connect(get_settings().database_url) as conn:
        result = _retriever(conn).retrieve(q, k, mode or get_settings().retrieval_mode)
    return {
        "articles": [{"id": a.id, "title": a.title, "context": a.context} for a in result.articles],
        "referenced": result.referenced,
        "dense": result.dense[:k],
        "keyword": result.keyword[:k],
        "timings_ms": {key: round(v, 1) for key, v in result.timings_ms.items()},
    }


@app.post("/api/ask")
def ask(body: AskRequest) -> dict:
    settings = get_settings()
    try:
        with db.connect(settings.database_url) as conn:
            library = Library(_retriever(conn), settings.retrieval_mode)
            response = respond(
                body.question,
                library,
                _generator(),
                body.k,
                settings.context_check,
                settings.agent,
                settings.agent_max_steps,
            )
    except GenerationError as e:
        log.warning("Generation failed (%s): %s", e.status_code, e)
        raise HTTPException(e.status_code, PUBLIC_ERRORS.get(e.status_code, DEFAULT_ERROR)) from e

    answer, research = response.answer, response.research
    usage_in = answer.input_tokens + (research.input_tokens if research else 0)
    usage_out = answer.output_tokens + (research.output_tokens if research else 0)
    return {
        "answer": {
            "refused": answer.refused,
            "model": answer.model,
            "invalid_citations": answer.invalid_citations,
            "insufficient": answer.insufficient,
            "missing": answer.missing,
            "segments": [
                {
                    "text": s.text,
                    "citations": [
                        {
                            "article_id": c.article_id,
                            "cited_text": c.cited_text,
                            "start_block": c.start_block,
                            "end_block": c.end_block,
                        }
                        for c in s.citations
                    ],
                }
                for s in answer.segments
            ],
        },
        "sources": [_source(a) for a in response.articles],
        "initial": [a.id for a in response.initial],
        "agent": (
            {
                "rule": research.rule,
                "steps": [
                    {"tool": st.tool, "args": st.args, "result": st.result} for st in research.steps
                ],
            }
            if research
            else None
        ),
        "timings_ms": response.timings_ms,
        "usage": {"input_tokens": usage_in, "output_tokens": usage_out},
    }
