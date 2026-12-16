"""Settings read from environment variables (with defaults for local development).

`get_settings()` validates them: a misspelled `AGENT` or `RETRIEVAL_MODE` fails when the program
starts, with the valid options, instead of on the first question.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, TypeVar, get_args

from rgpd_rag.errors import ConfigError

# The corpus ships inside the package, so `index` works from an installed wheel or image too.
CORPUS = Path(__file__).resolve().parent / "corpus" / "data" / "corpus.jsonl"

RetrievalMode = Literal["keyword", "dense", "hybrid", "rerank"]
LLMProvider = Literal["anthropic", "openai-compatible"]
AgentMode = Literal["off", "fallback", "always"]
RETRIEVAL_MODES: tuple[RetrievalMode, ...] = get_args(RetrievalMode)
LLM_PROVIDERS: tuple[LLMProvider, ...] = get_args(LLMProvider)
AGENT_MODES: tuple[AgentMode, ...] = get_args(AgentMode)


@dataclass(frozen=True)
class Settings:
    database_url: str
    embedding_model: str
    reranker_model: str  # empty = no reranker
    retrieval_mode: RetrievalMode
    claude_model: str
    corpus_path: Path
    top_k: int
    llm_provider: LLMProvider
    llm_base_url: str
    llm_model: str
    llm_api_key: str
    llm_reasoning_effort: str  # empty = not sent
    # Check whether the articles are enough before answering (answering/coverage.py).
    context_check: bool
    agent: AgentMode  # see answering/pipeline.py
    agent_max_steps: int
    # Host header values the API accepts (DNS rebinding protection). See api/security.py.
    allowed_hosts: tuple[str, ...] = ("localhost", "127.0.0.1", "[::1]")


T = TypeVar("T", bound=str)


def _choice(name: str, default: T, options: tuple[T, ...]) -> T:
    value = os.getenv(name, default).strip()
    for option in options:
        if value == option:
            return option
    raise ConfigError(f"{name}={value!r} no es válido. Opciones: {', '.join(options)}.")


def _int(name: str, default: int) -> int:
    value = os.getenv(name, str(default)).strip()
    if not value.isdigit() or int(value) < 1:
        raise ConfigError(
            f"{name}={value!r} no es válido: tiene que ser un número entero positivo."
        )
    return int(value)


def get_settings() -> Settings:
    """Reads and validates the settings. Raises `ConfigError` if any value is invalid."""
    settings = Settings(
        database_url=os.getenv("DATABASE_URL", "postgresql://rgpd:rgpd@localhost:5433/rgpd"),
        embedding_model=os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3"),
        # Off by default: in eval/retrieval.md it doesn't beat dense retrieval and adds
        # ~1.5 s per question. To try it: RERANKER_MODEL=BAAI/bge-reranker-v2-m3
        reranker_model=os.getenv("RERANKER_MODEL", ""),
        retrieval_mode=_choice("RETRIEVAL_MODE", "dense", RETRIEVAL_MODES),
        claude_model=os.getenv("CLAUDE_MODEL", "claude-opus-5-5"),
        corpus_path=Path(os.getenv("CORPUS_PATH", CORPUS)),
        top_k=_int("TOP_K", 6),
        # anthropic: Claude, with the API's native citations.
        # openai-compatible: Ollama, LM Studio, Groq, OpenRouter… (see llm/openai_compatible.py)
        llm_provider=_choice("LLM_PROVIDER", "anthropic", LLM_PROVIDERS),
        llm_base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        llm_model=os.getenv("LLM_MODEL", ""),
        llm_api_key=os.getenv("LLM_API_KEY", ""),
        llm_reasoning_effort=os.getenv("LLM_REASONING_EFFORT", ""),
        context_check=os.getenv("CONTEXT_CHECK", "1").lower() not in ("0", "false", "no", "off"),
        # fallback: the agent only searches when the check says the articles aren't enough.
        agent=_choice("AGENT", "fallback", AGENT_MODES),
        agent_max_steps=_int("AGENT_MAX_STEPS", 6),
        allowed_hosts=tuple(
            h.strip()
            for h in os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,[::1]").split(",")
            if h.strip()
        ),
    )
    if settings.retrieval_mode == "rerank" and not settings.reranker_model:
        raise ConfigError("RETRIEVAL_MODE=rerank necesita RERANKER_MODEL (ver .env.example).")
    return settings
