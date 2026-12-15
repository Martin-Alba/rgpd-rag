"""Elige con qué modelo se generan las respuestas según `LLM_PROVIDER`."""

from __future__ import annotations

from typing import Protocol

from .config import Settings
from .generation import Answer, ClaudeGenerator, GenerationError
from .sources import Article

PROVIDERS = ("anthropic", "openai-compatible")


class Generator(Protocol):
    model: str

    def answer(self, question: str, articles: list[Article]) -> Answer: ...

    def check(self, question: str, articles: list[Article]) -> str: ...


def make_generator(settings: Settings) -> Generator:
    if settings.llm_provider == "anthropic":
        return ClaudeGenerator(settings.claude_model)
    if settings.llm_provider == "openai-compatible":
        from .openai_compatible import OpenAICompatibleGenerator

        return OpenAICompatibleGenerator(
            settings.llm_base_url,
            settings.llm_model,
            api_key=settings.llm_api_key,
            reasoning_effort=settings.llm_reasoning_effort,
        )
    raise GenerationError(
        f"LLM_PROVIDER={settings.llm_provider!r} no es válido. Opciones: {', '.join(PROVIDERS)}.",
        503,
    )


def model_name(settings: Settings) -> str:
    return settings.claude_model if settings.llm_provider == "anthropic" else settings.llm_model
