import json

import httpx
import pytest

from rgpd_rag.errors import (
    ConfigError,
    GenerationError,
    ModelTimeout,
    ModelUnavailable,
    RateLimited,
)
from rgpd_rag.llm.openai_compatible import OpenAICompatibleGenerator, build_context, parse_citations
from rgpd_rag.models import Article

A33 = Article(
    id="RGPD-art-33",
    law="RGPD",
    kind="articulo",
    number="33",
    heading="Artículo 33. Notificación.",
    context="CAPÍTULO IV",
    url="",
    paragraphs=["1. En 72 horas.", "2. El encargado notificará sin dilación."],
)
A34 = Article(
    id="RGPD-art-34",
    law="RGPD",
    kind="articulo",
    number="34",
    heading="Artículo 34. Comunicación al interesado.",
    context="",
    url="",
    paragraphs=["1. Si hay alto riesgo, se comunica al interesado."],
)


def test_context_labels_every_paragraph_with_its_tag():
    ctx = build_context([A33, A34])
    assert "[RGPD-art-33.1] 1. En 72 horas." in ctx
    assert "[RGPD-art-33.2] 2. El encargado" in ctx
    assert "[RGPD-art-34.1]" in ctx
    assert "## RGPD · Artículo 33. Notificación. (CAPÍTULO IV)" in ctx


def test_tags_become_citations_and_disappear_from_the_text():
    text = "Hay 72 horas [RGPD-art-33.1]. Y se avisa al afectado [RGPD-art-34.1]."
    segments, invalid = parse_citations(text, [A33, A34])
    assert "".join(s.text for s in segments) == "Hay 72 horas. Y se avisa al afectado."
    assert [(c.article_id, c.start_block, c.end_block) for c in segments[0].citations] == [
        ("RGPD-art-33", 0, 1)
    ]
    assert segments[1].citations[0].cited_text.startswith("1. Si hay alto riesgo")
    assert invalid == []


def test_adjacent_and_comma_separated_tags_go_to_the_same_segment():
    for text in (
        "Plazos [RGPD-art-33.1][RGPD-art-33.2].",
        "Plazos [RGPD-art-33.1] [RGPD-art-33.2].",
        "Plazos [RGPD-art-33.1, RGPD-art-33.2].",
    ):
        segments, _ = parse_citations(text, [A33])
        assert segments[0].text == "Plazos"
        assert [c.start_block for c in segments[0].citations] == [0, 1], text


def test_invented_tags_are_dropped_and_reported():
    text = "Hay 72 horas [RGPD-art-33.1][RGPD-art-47.2]. Multa [LOPDGDD-art-72.1]."
    segments, invalid = parse_citations(text, [A33])
    assert invalid == ["RGPD-art-47.2", "LOPDGDD-art-72.1"]
    assert "".join(s.text for s in segments) == "Hay 72 horas. Multa."
    assert [c.article_id for s in segments for c in s.citations] == ["RGPD-art-33"]


def test_brackets_that_are_not_tags_stay_in_the_text():
    segments, invalid = parse_citations("Ver [nota 1] y el art. 33 [RGPD-art-33.1].", [A33])
    assert segments[0].text == "Ver [nota 1] y el art. 33"
    assert invalid == []


def test_duplicate_tags_in_one_segment_are_collapsed():
    segments, _ = parse_citations("Sí [RGPD-art-33.1][RGPD-art-33.1].", [A33])
    assert len(segments[0].citations) == 1


def _generator(handler, **kw):
    return OpenAICompatibleGenerator(
        "http://llm.test/v1", "qwen-test", transport=httpx.MockTransport(handler), **kw
    )


def _completion(content: str, **extra) -> dict:
    return {
        "model": "qwen-test",
        "choices": [
            {"message": {"role": "assistant", "content": content}, "finish_reason": "stop"}
        ],
        "usage": {"prompt_tokens": 900, "completion_tokens": 40},
        **extra,
    }


def test_round_trip_through_an_openai_compatible_server():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["auth"] = request.headers.get("authorization")
        seen["body"] = json.loads(request.content)
        return httpx.Response(
            200, json=_completion("<think>razono</think>Hay 72 horas [RGPD-art-33.1].")
        )

    gen = _generator(handler, api_key="sk-test", reasoning_effort="none")
    answer = gen.answer("¿Plazo?", [A33])

    assert seen["url"] == "http://llm.test/v1/chat/completions"
    assert seen["auth"] == "Bearer sk-test"
    assert seen["body"]["model"] == "qwen-test"
    assert seen["body"]["reasoning_effort"] == "none"
    assert "[RGPD-art-33.1] 1. En 72 horas." in seen["body"]["messages"][1]["content"]
    assert answer.text == "Hay 72 horas."
    assert answer.cited_ids == ["RGPD-art-33"]
    assert (answer.input_tokens, answer.output_tokens) == (900, 40)


def test_no_auth_header_or_reasoning_effort_unless_configured():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("authorization")
        seen["body"] = json.loads(request.content)
        return httpx.Response(200, json=_completion("Sí."))

    _generator(handler).answer("¿Plazo?", [A33])
    assert seen["auth"] is None
    assert "reasoning_effort" not in seen["body"]


def test_out_of_memory_on_the_server_gives_an_actionable_message():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, json={"error": "mlx runner failed: [METAL] Insufficient Memory"})

    with pytest.raises(GenerationError, match="sin memoria") as e:
        _generator(handler).answer("¿Plazo?", [A33])
    assert type(e.value) is GenerationError


def test_server_not_running_is_a_clear_error():
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("connection refused")

    with pytest.raises(GenerationError, match="servidor del modelo"):
        _generator(handler).answer("¿Plazo?", [A33])


def test_missing_model_name_is_rejected_up_front():
    with pytest.raises(ConfigError, match="LLM_MODEL"):
        OpenAICompatibleGenerator("http://llm.test/v1", "")


def test_article_level_tags_are_dropped_and_reported():
    # The prompt asks for paragraph tags; "[RGPD-art-33]" (or an invented article) must not
    # stay in the text or go uncounted.
    segments, invalid = parse_citations("En 72 horas [RGPD-art-33]. Y algo [RGPD-art-99].", [A33])
    assert "".join(s.text for s in segments) == "En 72 horas. Y algo."
    assert invalid == ["RGPD-art-33", "RGPD-art-99"]


@pytest.mark.parametrize(
    ("status", "error"),
    [
        (429, RateLimited),
        (503, ModelUnavailable),
        (504, ModelTimeout),
        (500, GenerationError),
        (400, GenerationError),
    ],
)
def test_server_status_codes_keep_their_meaning(status, error):
    gen = _generator(lambda r: httpx.Response(status, json={"error": {"message": "x"}}))
    with pytest.raises(GenerationError) as e:
        gen.answer("¿?", [A33])
    assert type(e.value) is error


@pytest.mark.parametrize(
    "response",
    [
        httpx.Response(200, json={"error": "overloaded"}),
        httpx.Response(200, json={"choices": []}),
        httpx.Response(200, json={"choices": [{"message": None}]}),
        httpx.Response(200, json=[1, 2]),
        httpx.Response(200, text="<html>proxy error</html>"),
        httpx.Response(500, json=[1, 2]),
    ],
)
def test_malformed_server_responses_are_generation_errors(response):
    """Instead of a KeyError or IndexError that would end as an unhandled 500."""
    gen = _generator(lambda r: response)
    for call in (gen.answer, gen.check):
        with pytest.raises(GenerationError):
            call("¿?", [A33])
    session = gen.agent_session("system", "user", [])
    with pytest.raises(GenerationError):
        session.next()


def test_every_response_reports_its_tokens_and_the_default_timeout_is_two_minutes():
    seen = []
    gen = _generator(lambda request: httpx.Response(200, json=_completion("SUFICIENTE: sí")))
    gen.on_usage = lambda i, o: seen.append((i, o))
    gen.check("¿Plazo?", [A33])
    gen.answer("¿Plazo?", [A33])
    assert seen == [(900, 40), (900, 40)]
    assert gen.http.timeout.read == 120
