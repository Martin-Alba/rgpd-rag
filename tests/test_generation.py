from types import SimpleNamespace as NS

import pytest

from rgpd_rag.llm.claude import FALLBACK_BETA, build_request, parse_response
from rgpd_rag.models import Article

ART = Article(
    id="RGPD-art-33",
    law="RGPD",
    kind="articulo",
    number="33",
    heading="Artículo 33. Notificación.",
    context="CAPÍTULO IV",
    url="",
    paragraphs=["1. En 72 horas.", "2. El encargado notificará sin dilación."],
)


def test_request_sends_one_search_result_per_article_with_one_block_per_paragraph():
    req = build_request("claude-opus-5-5", "¿Plazo?", [ART])
    content = req["messages"][0]["content"]
    result, question = content
    assert result["type"] == "search_result"
    assert result["source"] == "RGPD-art-33"
    assert result["citations"] == {"enabled": True}
    assert [b["text"] for b in result["content"]] == ART.paragraphs
    assert question == {"type": "text", "text": "¿Plazo?"}
    assert req["fallbacks"] == "default" and req["betas"] == [FALLBACK_BETA]


def _citation(**kw):
    base = {
        "type": "search_result_location",
        "source": "RGPD-art-33",
        "title": "t",
        "cited_text": "1. En 72 horas.",
        "search_result_index": 0,
        "start_block_index": 0,
        "end_block_index": 1,
    }
    return NS(**{**base, **kw})


def test_parse_response_keeps_segments_and_citations():
    response = NS(
        model="claude-opus-5-5",
        stop_reason="end_turn",
        usage=NS(input_tokens=100, output_tokens=20),
        content=[
            NS(type="thinking", thinking=""),
            NS(type="text", text="Hay que notificarlo en 72 horas", citations=[_citation()]),
            NS(type="text", text=".", citations=None),
        ],
    )
    answer = parse_response(response)
    assert answer.text == "Hay que notificarlo en 72 horas."
    assert answer.cited_ids == ["RGPD-art-33"]
    assert answer.segments[0].citations[0].end_block == 1
    assert (answer.input_tokens, answer.output_tokens) == (100, 20)


def test_parse_response_flags_refusals_without_reading_content():
    response = NS(model="m", stop_reason="refusal", usage=None, content=[])
    answer = parse_response(response)
    assert answer.refused and answer.segments == []


def test_missing_api_key_becomes_a_clear_error(monkeypatch):
    import anthropic
    import pytest

    from rgpd_rag.errors import MissingCredentials
    from rgpd_rag.llm.claude import ClaudeGenerator

    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_AUTH_TOKEN", raising=False)
    client = anthropic.Anthropic(api_key=None)
    with pytest.raises(MissingCredentials):
        ClaudeGenerator("claude-opus-5-5", client).answer("¿Plazo?", [ART])


def test_full_round_trip_through_the_sdk_with_a_mocked_api():
    """Goes through the real SDK: it serializes the request and validates the response."""
    import json

    import anthropic
    import httpx2

    from rgpd_rag.llm.claude import answer_question

    seen = {}

    def handler(request: httpx2.Request) -> httpx2.Response:
        seen["headers"] = request.headers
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
                "usage": {"input_tokens": 321, "output_tokens": 12},
                "content": [
                    {
                        "type": "text",
                        "text": "Debe notificarse en 72 horas",
                        "citations": [
                            {
                                "type": "search_result_location",
                                "cited_text": "1. En 72 horas.",
                                "source": "RGPD-art-33",
                                "title": "RGPD · Artículo 33. Notificación.",
                                "search_result_index": 0,
                                "start_block_index": 0,
                                "end_block_index": 1,
                            }
                        ],
                    },
                    {"type": "text", "text": "."},
                ],
            },
        )

    client = anthropic.Anthropic(
        api_key="test", http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    answer = answer_question(client, "claude-opus-5-5", "¿Plazo?", [ART])

    body = seen["body"]
    assert FALLBACK_BETA in seen["headers"]["anthropic-beta"]
    assert body["fallbacks"] == "default"
    assert body["messages"][0]["content"][0]["type"] == "search_result"
    assert "betas" not in body  # sent as a header, not in the body
    assert answer.text == "Debe notificarse en 72 horas."
    assert answer.cited_ids == ["RGPD-art-33"]
    assert answer.input_tokens == 321


@pytest.mark.parametrize(
    ("failure", "error"),
    [
        ("timeout", "ModelTimeout"),
        (529, "ModelUnavailable"),
        (503, "ModelUnavailable"),
        (429, "RateLimited"),
        (500, "GenerationError"),
    ],
)
def test_claude_errors_keep_their_meaning(failure, error):
    """A timeout, an overloaded API or a rate limit each get their own error."""
    import anthropic
    import httpx2

    from rgpd_rag.errors import GenerationError
    from rgpd_rag.llm.claude import ClaudeGenerator

    def handler(request: httpx2.Request) -> httpx2.Response:
        if failure == "timeout":
            raise httpx2.ReadTimeout("timed out", request=request)
        return httpx2.Response(failure, json={"type": "error", "error": {"type": "x"}})

    client = anthropic.Anthropic(
        api_key="test",
        max_retries=0,
        http_client=httpx2.Client(transport=httpx2.MockTransport(handler)),
    )
    with pytest.raises(GenerationError) as e:
        ClaudeGenerator("claude-opus-5-5", client).answer("¿Plazo?", [ART])
    assert type(e.value).__name__ == error


def test_claude_reports_the_tokens_of_checks_and_agent_steps():
    from types import SimpleNamespace

    from rgpd_rag.llm.claude import ClaudeGenerator

    def response(text):
        return SimpleNamespace(
            usage=SimpleNamespace(input_tokens=500, output_tokens=7),
            content=[SimpleNamespace(type="text", text=text)],
        )

    client = SimpleNamespace(
        messages=SimpleNamespace(create=lambda **kw: response("SUFICIENTE: sí"))
    )
    gen = ClaudeGenerator("claude-opus-5-5", client)
    seen = []
    gen.on_usage = lambda i, o: seen.append((i, o))
    gen.check("¿Plazo?", [ART])
    gen.agent_session("sistema", "pregunta", []).next()
    assert seen == [(500, 7), (500, 7)]
