import json

import pytest

from rgpd_rag.answering.coverage import CHECK_INSTRUCTION, parse_coverage
from rgpd_rag.answering.pipeline import respond
from rgpd_rag.models import Answer, Article, Segment

from .test_agent import FakeLibrary

ART = Article("RGPD-art-33", "RGPD", "articulo", "33", "Artículo 33.", "", "", ["1. En 72 horas."])


@pytest.mark.parametrize(
    ("text", "sufficient", "missing"),
    [
        ("SUFICIENTE: sí\nFALTA: nada", True, ""),
        ("SUFICIENTE: si\nFALTA: Nada.", True, ""),
        (
            "SUFICIENTE: no\nFALTA: el artículo sobre datos de salud",
            False,
            "el artículo sobre datos de salud",
        ),
        (
            "**SUFICIENTE:** No\n**FALTA:** la regla del responsable",
            False,
            "la regla del responsable",
        ),
        ("suficiente: NO", False, ""),
    ],
)
def test_parse_coverage(text, sufficient, missing):
    c = parse_coverage(text)
    assert (c.sufficient, c.missing, c.parsed) == (sufficient, missing, True)


def test_unreadable_verdict_fails_open():
    c = parse_coverage("Creo que sí, más o menos.")
    assert c.sufficient and not c.parsed


class Spy:
    model = "spy"

    def __init__(self, verdict):
        self.verdict, self.calls = verdict, []

    def check(self, question, articles):
        self.calls.append("check")
        return self.verdict

    def answer(self, question, articles):
        self.calls.append("answer")
        return Answer([Segment("Respuesta.")], "spy")


def test_insufficient_context_skips_the_answer_and_says_what_is_missing():
    spy = Spy("SUFICIENTE: no\nFALTA: El artículo 9 sobre categorías especiales")
    answer = respond("¿Datos de salud?", FakeLibrary(), spy, agent="off").answer
    assert spy.calls == ["check"]
    assert answer.insufficient and answer.cited_ids == []
    assert "no bastan" in answer.text
    assert "Falta: el artículo 9 sobre categorías especiales." in answer.text


def test_sufficient_context_answers_and_records_check_time():
    spy = Spy("REGLA: [RGPD-art-6.1]\nSUFICIENTE: sí\nFALTA: nada")
    response = respond("¿licitud?", FakeLibrary(), spy, agent="off")
    assert spy.calls == ["check", "answer"]
    assert not response.answer.insufficient
    assert {"search", "check", "generation"} <= set(response.timings_ms)


def test_check_can_be_disabled():
    spy = Spy("SUFICIENTE: no")
    respond("¿Plazo?", FakeLibrary(), spy, check=False, agent="off")
    assert spy.calls == ["answer"]


def test_local_check_reuses_the_answer_prompt_as_prefix():
    import httpx

    from rgpd_rag.llm.openai_compatible import OpenAICompatibleGenerator

    bodies = []

    def handler(request):
        bodies.append(json.loads(request.content))
        return httpx.Response(
            200, json={"choices": [{"message": {"content": "SUFICIENTE: sí"}}], "usage": {}}
        )

    gen = OpenAICompatibleGenerator(
        "http://llm.test/v1", "m", transport=httpx.MockTransport(handler)
    )
    assert gen.check("¿Plazo?", [ART]) == "SUFICIENTE: sí"
    check_body = bodies[0]
    answer_body = gen.build_request("¿Plazo?", [ART])
    assert check_body["messages"][0] == answer_body["messages"][0]
    assert check_body["messages"][1]["content"].startswith(answer_body["messages"][1]["content"])
    assert check_body["messages"][1]["content"].endswith(CHECK_INSTRUCTION)
    assert check_body["max_tokens"] == 300


def test_claude_check_through_the_sdk_with_a_mocked_api():
    import anthropic
    import httpx2

    from rgpd_rag.llm.claude import ClaudeGenerator

    seen = {}

    def handler(request):
        seen["body"] = json.loads(request.content)
        return httpx2.Response(
            200,
            json={
                "id": "msg_test",
                "type": "message",
                "role": "assistant",
                "model": "claude-opus-5-5",
                "stop_reason": "end_turn",
                "stop_sequence": None,
                "usage": {"input_tokens": 10, "output_tokens": 5},
                "content": [{"type": "text", "text": "SUFICIENTE: no\nFALTA: el art. 9"}],
            },
        )

    client = anthropic.Anthropic(
        api_key="test", http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    text = ClaudeGenerator("claude-opus-5-5", client).check("¿Salud?", [ART])
    assert parse_coverage(text).missing == "el art. 9"
    body = seen["body"]
    assert body["output_config"] == {"effort": "low"}
    assert "[RGPD-art-33.1]" in body["messages"][0]["content"]
    assert body["messages"][0]["content"].endswith(CHECK_INSTRUCTION)


def test_claude_check_without_key_is_a_clear_error(monkeypatch):
    import anthropic

    from rgpd_rag.errors import MissingCredentials
    from rgpd_rag.llm.claude import ClaudeGenerator

    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_AUTH_TOKEN", raising=False)
    with pytest.raises(MissingCredentials):
        ClaudeGenerator("claude-opus-5-5", anthropic.Anthropic(api_key=None)).check("¿?", [ART])


VALID = {"RGPD-art-33.1", "RGPD-cons-85.1"}


@pytest.mark.parametrize(
    ("text", "sufficient"),
    [
        ("REGLA: [RGPD-art-33.1]\nSUFICIENTE: sí\nFALTA: nada", True),
        # Only a recital: it isn't the rule, even if the model says "yes".
        ("REGLA: [RGPD-cons-85.1]\nSUFICIENTE: sí\nFALTA: nada", False),
        # Tag that isn't in the context.
        ("REGLA: [RGPD-art-9.1]\nSUFICIENTE: sí\nFALTA: nada", False),
        ("REGLA: ninguna\nSUFICIENTE: sí\nFALTA: nada", False),
        # Without a REGLA line there is nothing to verify: not enough.
        ("SUFICIENTE: sí\nFALTA: nada", False),
    ],
)
def test_the_rule_must_be_a_normative_paragraph_from_the_context(text, sufficient):
    c = parse_coverage(text, VALID)
    assert c.sufficient is sufficient
    if not sufficient:
        assert c.missing


def test_rule_tags_are_kept():
    c = parse_coverage("REGLA: [RGPD-art-33.1], [RGPD-cons-85.1]\nSUFICIENTE: sí", VALID)
    assert c.rule == ["RGPD-art-33.1", "RGPD-cons-85.1"] and c.sufficient


def test_without_context_tags_the_verdict_alone_is_read():
    # parse_coverage without `valid_tags` (no context to validate against) reads only the verdict.
    assert parse_coverage("SUFICIENTE: sí").sufficient
    assert not parse_coverage("SUFICIENTE: no").sufficient


@pytest.mark.parametrize(
    "text",
    [
        "REGLA: ninguna\n**SUFICIENTE**: no\n**FALTA**: el plazo",
        "**REGLA:** ninguna\n**SUFICIENTE:** no\n**FALTA:** el plazo",
    ],
)
def test_bold_labels_are_still_read(text):
    # Local models often bold the labels. A "no" must not be read as unparseable (fail open).
    coverage = parse_coverage(text, {"RGPD-art-6.1"})
    assert coverage.parsed and not coverage.sufficient
    assert coverage.missing == "el plazo"


def test_bold_rule_label_is_still_grounded():
    coverage = parse_coverage("**REGLA:** [RGPD-art-6.1]\n**SUFICIENTE:** sí", {"RGPD-art-6.1"})
    assert coverage.sufficient and coverage.rule == ["RGPD-art-6.1"]
