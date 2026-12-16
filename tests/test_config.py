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


def test_limits_and_timeout_have_safe_defaults(monkeypatch):
    for name in (
        "LLM_TIMEOUT",
        "QUESTIONS_PER_MINUTE",
        "QUESTIONS_PER_DAY",
        "SEARCHES_PER_MINUTE",
        "MAX_CONCURRENT_QUESTIONS",
        "DAILY_TOKEN_BUDGET",
        "API_DOCS",
    ):
        monkeypatch.delenv(name, raising=False)
    s = get_settings()
    assert (s.llm_timeout, s.questions_per_minute, s.questions_per_day) == (120, 5, 50)
    assert (s.searches_per_minute, s.max_concurrent_questions) == (60, 4)
    assert (s.daily_token_budget, s.api_docs) == (1_000_000, False)


def test_limits_accept_zero_to_turn_them_off(monkeypatch):
    monkeypatch.setenv("QUESTIONS_PER_DAY", "0")
    monkeypatch.setenv("DAILY_TOKEN_BUDGET", "0")
    monkeypatch.setenv("API_DOCS", "1")
    s = get_settings()
    assert (s.questions_per_day, s.daily_token_budget, s.api_docs) == (0, 0, True)


@pytest.mark.parametrize(
    ("name", "value", "message"),
    [
        ("QUESTIONS_PER_MINUTE", "-1", "0 = sin límite"),
        ("DAILY_TOKEN_BUDGET", "1e6", "0 = sin límite"),
        ("MAX_CONCURRENT_QUESTIONS", "0", "entero positivo"),
        ("LLM_TIMEOUT", "0", "entero positivo"),
    ],
)
def test_invalid_limits_fail_at_startup(monkeypatch, name, value, message):
    monkeypatch.setenv(name, value)
    with pytest.raises(ConfigError, match=message):
        get_settings()


def test_settings_repr_hides_the_secrets(monkeypatch):
    # A stray log line, traceback or monitoring tool must not leak the key or the DB password.
    monkeypatch.setenv("LLM_API_KEY", "sk-should-not-appear")
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:pw-should-not-appear@h:5432/db")
    text = repr(get_settings())
    assert "sk-should-not-appear" not in text
    assert "pw-should-not-appear" not in text
