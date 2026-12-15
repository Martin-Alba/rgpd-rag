from dataclasses import replace
from pathlib import Path

import pytest

from rgpd_rag.config import Settings
from rgpd_rag.evaluate import Question
from rgpd_rag.evaluate_answers import evaluate_answers, report_name, summary, to_markdown
from rgpd_rag.generation import Answer, Citation, ClaudeGenerator, GenerationError, Segment
from rgpd_rag.openai_compatible import OpenAICompatibleGenerator
from rgpd_rag.providers import make_generator, model_name
from rgpd_rag.retrieval import RetrievalResult
from rgpd_rag.sources import Article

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
    with pytest.raises(GenerationError, match="no es válido"):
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
        # «Basta» solo si el artículo 33 está en el contexto o es la pregunta del error.
        ok = any(a.id == "RGPD-art-33" for a in articles) or "error" in question
        rule = "REGLA: [RGPD-art-33.1]\n" if ok else "REGLA: ninguna\n"
        return rule + "SUFICIENTE: " + ("sí" if ok else "no") + "\nFALTA: la regla concreta"

    def answer(self, question, articles):
        if "error" in question:
            raise GenerationError("sin memoria")
        first = articles[0]
        cit = Citation(first.id, first.title, "1. Texto.", 0, 1)
        return Answer([Segment("Respuesta", [cit])], "fake", invalid_citations=["RGPD-art-99.1"])


def test_answer_eval_separates_retrieval_misses_from_model_misses():
    questions = [
        Question("nos han hackeado", ["RGPD-art-33"]),  # en contexto y citado
        Question("¿mi jefe?", ["RGPD-art-88"]),  # no llega al contexto: no cuenta
        Question("provoca un error", ["RGPD-art-5"]),
    ]
    results = evaluate_answers(
        FakeRetriever(),
        FakeGenerator(),
        questions,
        k=6,
        check=False,
        agent="off",
        progress=lambda *_: None,
    )
    s = summary(results)
    assert s["errores"] == 1
    assert s["esperado_en_contexto"] == 1 and s["cita_esperado"] == 1.0
    assert (s["citas_validas"], s["citas_inventadas"]) == (2, 2)
    report = to_markdown(results, "fake", "openai-compatible", 6)
    assert "Respuesta[RGPD-art-33 §1]" in report
    assert "> Error: sin memoria" in report
    assert summary(results[1:2])["cita_esperado"] is None  # nada que medir, no 0 %
    assert report_name("qwen3.8:27b-mlx") == "generacion-qwen3-8-27b-mlx.md"


def test_check_metrics_and_removing_expected_articles():
    questions = [
        Question("nos han hackeado", ["RGPD-art-33"]),
        Question("¿mi jefe?", ["RGPD-art-88"]),
    ]
    quiet = dict(progress=lambda *_: None, agent="off")

    normal = evaluate_answers(FakeRetriever(), FakeGenerator(), questions, k=6, **quiet)
    s = summary(normal)
    assert s["alarma_con_esperado"] == 0.0  # el 33 estaba: no hay falsa alarma
    assert s["alarma_sin_esperado"] == 1.0  # el 88 no estaba: detectado
    assert normal[1].answer.missing == "la regla concreta"
    assert s["respondidas"] == 1

    removed = evaluate_answers(
        FakeRetriever(), FakeGenerator(), questions, k=6, without_expected=True, **quiet
    )
    assert "RGPD-art-33" not in removed[0].context_ids
    assert all(r.insufficient for r in removed)
    assert summary(removed)["alarma_sin_esperado"] == 1.0

    report = to_markdown(removed, "fake", "openai-compatible", 6, True, True)
    assert "ocultos" in report and "--sin-esperado" in report
    assert report_name("m", check=True, without_expected=True) == "generacion-m-sin-esperado.md"
    assert report_name("m", check=False) == "generacion-m-sin-comprobacion.md"
    assert "sin agente" in to_markdown(removed, "fake", "x", 6, check=False)
    assert "agente `fallback`" in report
