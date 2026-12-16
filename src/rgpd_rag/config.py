"""Settings read from environment variables (with defaults for local development)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    database_url: str
    embedding_model: str
    reranker_model: str  # empty = no reranker
    retrieval_mode: str  # keyword | dense | hybrid | rerank
    claude_model: str
    corpus_path: Path
    top_k: int
    llm_provider: str  # anthropic | openai-compatible
    llm_base_url: str
    llm_model: str
    llm_api_key: str
    llm_reasoning_effort: str  # empty = not sent
    context_check: bool  # check whether the articles are enough before answering (coverage.py)
    agent: str  # off | fallback | always (pipeline.py)
    agent_max_steps: int
    # Host header values the API accepts (DNS rebinding protection). See security.py.
    allowed_hosts: tuple[str, ...] = ("localhost", "127.0.0.1", "[::1]")


def get_settings() -> Settings:
    return Settings(
        database_url=os.getenv("DATABASE_URL", "postgresql://rgpd:rgpd@localhost:5433/rgpd"),
        embedding_model=os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3"),
        # Off by default: in eval/retrieval.md it doesn't beat dense retrieval and adds
        # ~1.5 s per question. To try it: RERANKER_MODEL=BAAI/bge-reranker-v2-m3
        reranker_model=os.getenv("RERANKER_MODEL", ""),
        retrieval_mode=os.getenv("RETRIEVAL_MODE", "dense"),
        claude_model=os.getenv("CLAUDE_MODEL", "claude-opus-5-5"),
        corpus_path=Path(os.getenv("CORPUS_PATH", ROOT / "data" / "corpus.jsonl")),
        top_k=int(os.getenv("TOP_K", "6")),
        # anthropic: Claude, with the API's native citations.
        # openai-compatible: Ollama, LM Studio, Groq, OpenRouter… (see openai_compatible.py)
        llm_provider=os.getenv("LLM_PROVIDER", "anthropic"),
        llm_base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        llm_model=os.getenv("LLM_MODEL", ""),
        llm_api_key=os.getenv("LLM_API_KEY", ""),
        llm_reasoning_effort=os.getenv("LLM_REASONING_EFFORT", ""),
        context_check=os.getenv("CONTEXT_CHECK", "1").lower() not in ("0", "false", "no", "off"),
        # fallback: the agent only searches when the check says the articles aren't enough.
        agent=os.getenv("AGENT", "fallback"),
        agent_max_steps=int(os.getenv("AGENT_MAX_STEPS", "6")),
        allowed_hosts=tuple(
            h.strip()
            for h in os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,[::1]").split(",")
            if h.strip()
        ),
    )
