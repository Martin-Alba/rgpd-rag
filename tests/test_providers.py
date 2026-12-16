from dataclasses import replace
from pathlib import Path

import pytest

from rgpd_rag.config import Settings
from rgpd_rag.errors import ConfigError, GenerationError
from rgpd_rag.evaluation.answers import evaluate_answers, report_name, summary, to_markdown
from rgpd_rag.evaluation.retrieval import Question
from rgpd_rag.llm.claude import ClaudeGenerator
from rgpd_rag.llm.openai_compatible import OpenAICompatibleGenerator
from rgpd_rag.llm.providers import make_generator, model_name
from rgpd_rag.models import Answer, Article, Citation, Segment
from rgpd_rag.search.library import Library
from rgpd_rag.search.retrieval import RetrievalResult

SETTINGS = Settings(
    database_url="",
    embedding_model="m",
    reranker_model="",
    retrieval_mode="dense",
    claude_model="claude-opus-5-5",
    corpus_path=Path("x"),
    top_k=6,
    llm_provider="anthropic",
    llm_base_url="http://localhost:11434/v1",
    llm_model="qwen-test",
    llm_api_key="",
    llm_reasoning_effort="",
    context_check=True,
    agent="fallback",
    agent_max_steps=6,
)


def test_provider_selection():
    assert isinstance(make_generator(SETTINGS), ClaudeGenerator)
    assert model_name(SETTINGS) == "claude-opus-5-5"
    local = replace(SETTINGS, llm_provider="openai-compatible")
    assert isinstance(make_generator(local), OpenAICompatibleGenerator)
    assert model_name(local) == "qwen-test"
    with pytest.raises(ConfigError, match="no es válido"):
        make_generator(replace(SETTINGS, llm_provider="gpt"))


def _article(id_: str) -> Article:
    return Article(id_, "RGPD", "articulo", "1", id_, "", "", ["1. Texto."])


class FakeRetriever:
    def retrieve(self, question, k, mode="dense"):
        ids = ["RGPD-art-33", "RGPD-art-5"] if "hack" in question else ["RGPD-art-5"]
        return RetrievalResult(ranking=ids, articles=[_article(i) for i in ids])


class FakeGenerator:
    model = "fake"

    def check(self, question, articles):
        # "Enough" only if article 33 is in the context or it is the error question.
        ok = any(a.id == "RGPD-art-33" for a in articles) or "error" in question
        rule = "REGLA: [RGPD-art-33.1]\n" if ok else "REGLA: ninguna\n"
        return rule + "SUFICIENTE: " + ("sí" if ok else "no") + "\nFALTA: la regla concreta"

    def answer(self, question, articles):
        if "error" in question:
            raise GenerationError("sin memoria")
        first = articles[0]
        cit = Citation(first.id, first.title, "1. Texto.", 0, 1)
        return Answer([Segment("Respuesta", [cit])], "fake", invalid_citations=["RGPD-art-99.1"])


def _library(exclude=()):
    return Library(FakeRetriever(), "dense", exclude)


def test_answer_eval_separates_retrieval_misses_from_model_misses():
    questions = [
        Question("nos han hackeado", ["RGPD-art-33"]),  # in context and cited
        Question("¿mi jefe?", ["RGPD-art-88"]),  # never reaches the context: not counted
        Question("provoca un error", ["RGPD-art-5"]),
    ]
    results = evaluate_answers(
        _library,
        FakeGenerator(),
        questions,
        k=6,
        check=False,
        agent="off",
        progress=lambda *_: None,
    )
    s = summary(results)
    assert s["errors"] == 1
    assert s["expected_present"] == 1 and s["cites_expected"] == 1.0
    assert (s["valid_citations"], s["invented_citations"]) == (2, 2)
    report = to_markdown(results, "fake", "openai-compatible", 6)
    assert "Respuesta[RGPD-art-33 §1]" in report
    assert "> Error: sin memoria" in report
    assert summary(results[1:2])["cites_expected"] is None  # nothing to measure, not 0 %
    assert report_name("qwen3.8:27b-mlx") == "answers-qwen3-8-27b-mlx.md"


def test_check_metrics_and_removing_expected_articles():
    questions = [
        Question("nos han hackeado", ["RGPD-art-33"]),
        Question("¿mi jefe?", ["RGPD-art-88"]),
    ]
    quiet = {"progress": lambda *_: None, "agent": "off"}

    normal = evaluate_answers(_library, FakeGenerator(), questions, k=6, **quiet)
    s = summary(normal)
    assert s["alarm_with_expected"] == 0.0  # 33 was there: no false alarm
    assert s["alarm_without_expected"] == 1.0  # 88 wasn't there: detected
    assert normal[1].answer.missing == "la regla concreta"
    assert s["answered"] == 1

    removed = evaluate_answers(
        _library, FakeGenerator(), questions, k=6, without_expected=True, **quiet
    )
    assert "RGPD-art-33" not in removed[0].context_ids
    assert all(r.insufficient for r in removed)
    assert summary(removed)["alarm_without_expected"] == 1.0

    report = to_markdown(removed, "fake", "openai-compatible", 6, True, True)
    assert "hidden" in report and "--without-expected" in report
    assert report_name("m", check=True, without_expected=True) == "answers-m-without-expected.md"
    assert report_name("m", check=False) == "answers-m-no-check.md"
    assert "no agent" in to_markdown(removed, "fake", "x", 6, check=False)
    assert "agent `fallback`" in report


def test_refusals_are_not_counted_as_errors():
    class Refuses(FakeGenerator):
        def answer(self, question, articles):
            return Answer([], "fake", refused=True)

    results = evaluate_answers(
        _library,
        Refuses(),
        [Question("nos han hackeado", ["RGPD-art-33"]), Question("¿y esto?", ["RGPD-art-5"])],
        k=6,
        check=False,
        agent="off",
        progress=lambda *_: None,
    )
    s = summary(results)
    assert (s["errors"], s["refused"], s["answered"]) == (0, 2, 0)
    report = to_markdown(results, "fake", "openai-compatible", 6)
    assert "| Refused by the model | 2 |" in report
    assert "| Answered / “not enough” | 0 / 0 |" in report
