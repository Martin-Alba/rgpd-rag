"""Configuración leída de variables de entorno (con valores por defecto para desarrollo local)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    database_url: str
    embedding_model: str
    reranker_model: str  # vacío = sin reranker
    retrieval_mode: str  # keyword | dense | hybrid | rerank
    claude_model: str
    corpus_path: Path
    top_k: int
    llm_provider: str  # anthropic | openai-compatible
    llm_base_url: str
    llm_model: str
    llm_api_key: str
    llm_reasoning_effort: str  # vacío = no se envía
    context_check: bool  # comprobar si los artículos bastan antes de responder (coverage.py)
    agent: str  # off | fallback | always (pipeline.py)
    agent_max_steps: int


def get_settings() -> Settings:
    return Settings(
        database_url=os.getenv("DATABASE_URL", "postgresql://rgpd:rgpd@localhost:5433/rgpd"),
        embedding_model=os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3"),
        # Desactivado por defecto: en eval/resultados.md no mejora a la búsqueda semántica
        # y añade ~1,5 s por pregunta. Para probarlo: RERANKER_MODEL=BAAI/bge-reranker-v2-m3
        reranker_model=os.getenv("RERANKER_MODEL", ""),
        retrieval_mode=os.getenv("RETRIEVAL_MODE", "dense"),
        claude_model=os.getenv("CLAUDE_MODEL", "claude-opus-5-5"),
        corpus_path=Path(os.getenv("CORPUS_PATH", ROOT / "data" / "corpus.jsonl")),
        top_k=int(os.getenv("TOP_K", "6")),
        # anthropic: Claude, con citas nativas de la API.
        # openai-compatible: Ollama, LM Studio, Groq, OpenRouter… (ver openai_compatible.py)
        llm_provider=os.getenv("LLM_PROVIDER", "anthropic"),
        llm_base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        llm_model=os.getenv("LLM_MODEL", ""),
        llm_api_key=os.getenv("LLM_API_KEY", ""),
        llm_reasoning_effort=os.getenv("LLM_REASONING_EFFORT", ""),
        context_check=os.getenv("CONTEXT_CHECK", "1").lower() not in ("0", "false", "no", "off"),
        # fallback: el agente solo busca cuando la comprobación dice que los artículos no bastan.
        agent=os.getenv("AGENT", "fallback"),
        agent_max_steps=int(os.getenv("AGENT_MAX_STEPS", "6")),
    )
