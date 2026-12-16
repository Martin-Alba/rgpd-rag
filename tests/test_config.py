import pytest

from rgpd_rag.config import get_settings
from rgpd_rag.errors import ConfigError


def test_defaults_are_valid(monkeypatch):
    for name in ("AGENT", "RETRIEVAL_MODE", "LLM_PROVIDER", "TOP_K", "AGENT_MAX_STEPS"):
        monkeypatch.delenv(name, raising=False)
    s = get_settings()
    assert (s.agent, s.retrieval_mode, s.llm_provider, s.top_k) == (
        "fallback",
        "dense",
        "anthropic",
        6,
    )


@pytest.mark.parametrize(
    ("name", "value", "message"),
    [
        ("AGENT", "siempre", "off, fallback, always"),
        ("RETRIEVAL_MODE", "vector", "keyword, dense, hybrid, rerank"),
        ("LLM_PROVIDER", "gpt", "anthropic, openai-compatible"),
        ("TOP_K", "0", "entero positivo"),
        ("TOP_K", "seis", "entero positivo"),
        ("AGENT_MAX_STEPS", "-1", "entero positivo"),
    ],
)
def test_invalid_values_fail_at_startup_with_the_options(monkeypatch, name, value, message):
    monkeypatch.setenv(name, value)
    with pytest.raises(ConfigError, match=message):
        get_settings()


def test_rerank_needs_a_reranker_model(monkeypatch):
    monkeypatch.setenv("RETRIEVAL_MODE", "rerank")
    monkeypatch.setenv("RERANKER_MODEL", "")
    with pytest.raises(ConfigError, match="RERANKER_MODEL"):
        get_settings()
    monkeypatch.setenv("RERANKER_MODEL", "BAAI/bge-reranker-v2-m3")
    assert get_settings().retrieval_mode == "rerank"
