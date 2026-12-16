"""Picks the model that generates answers, based on `LLM_PROVIDER`."""

from __future__ import annotations

from .config import LLM_PROVIDERS, Settings
from .errors import ConfigError
from .generation import ClaudeGenerator
from .models import LLM
from .openai_compatible import OpenAICompatibleGenerator


def make_generator(settings: Settings) -> LLM:
    if settings.llm_provider == "anthropic":
        return ClaudeGenerator(settings.claude_model)
    if settings.llm_provider == "openai-compatible":
        return OpenAICompatibleGenerator(
            settings.llm_base_url,
            settings.llm_model,
            api_key=settings.llm_api_key,
            reasoning_effort=settings.llm_reasoning_effort,
        )
    options = ", ".join(LLM_PROVIDERS)
    raise ConfigError(f"LLM_PROVIDER={settings.llm_provider!r} no es válido. Opciones: {options}.")


def model_name(settings: Settings) -> str:
    return settings.claude_model if settings.llm_provider == "anthropic" else settings.llm_model
