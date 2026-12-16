"""The API's response contract (what the web UI reads), on fake services: no database or model."""

import json
from dataclasses import replace

from fastapi.testclient import TestClient

from rgpd_rag.api.app import create_app
from rgpd_rag.errors import ModelTimeout
from rgpd_rag.models import Answer, Citation, Segment, ToolCall

from .conftest import FakeDatabase, FakeRetriever, FakeServices, article

ART33 = article("RGPD-art-33", "1. En 72 horas.", "2. El encargado notificará.")


class Model:
    """A fake LLM: the check passes or not, and the agent follows a script."""

    model = "fake-model"

    def __init__(self, enough: bool = True, script=()):
        self.enough, self.script = enough, list(script)

    def check(self, question, articles):
        return "REGLA: [RGPD-art-33.1]\nSUFICIENTE: sí" if self.enough else "SUFICIENTE: no"

    def answer(self, question, articles):
        a = articles[0]
        return Answer(
            [
                Segment("En 72 horas", [Citation(a.id, a.title, a.paragraphs[0], 0, 1)]),
                Segment("."),
            ],
            self.model,
            input_tokens=100,
            output_tokens=10,
        )

    def agent_session(self, system, user, tools):
        model = self

        class Session:
            input_tokens = output_tokens = 5

            def next(self):
                calls = model.script.pop(0) if model.script else []
                return "", [ToolCall(f"c{n}", name, args) for n, (name, args) in enumerate(calls)]

            def add_results(self, results):
                pass

            def add_user(self, text):
                pass

        return Session()


def _client(services: FakeServices) -> TestClient:
    return TestClient(create_app(services=services), base_url="http://127.0.0.1")


def test_ask_returns_segments_citations_sources_and_usage():
    services = FakeServices(generator=Model(), retriever=FakeRetriever([ART33]))
    r = _client(services).post("/api/ask", json={"question": "¿Plazo para notificar?"})
    assert r.status_code == 200
    data = r.json()
    assert data["answer"] == {
        "model": "fake-model",
        "segments": [
            {
                "text": "En 72 horas",
                "citations": [
                    {
                        "article_id": "RGPD-art-33",
                        "cited_text": "1. En 72 horas.",
                        "start_block": 0,
                        "end_block": 1,
                    }
                ],
            },
            {"text": ".", "citations": []},
        ],
        "refused": False,
        "insufficient": False,
        "missing": "",
        "invalid_citations": [],
    }
    assert data["sources"] == [
        {
            "id": "RGPD-art-33",
            "title": "RGPD · RGPD-art-33",
            "context": "",
            "url": "https://www.boe.es/RGPD-art-33",
            "paragraphs": ["1. En 72 horas.", "2. El encargado notificará."],
        }
    ]
    assert data["initial"] == ["RGPD-art-33"] and data["agent"] is None
    assert data["usage"] == {"input_tokens": 100, "output_tokens": 10}
    assert {"search", "check", "generation"} <= set(data["timings_ms"])


def test_ask_includes_the_agent_steps_when_it_runs():
    script = [
        [("leer", {"ids": ["RGPD-art-33"]})],
        [("terminar", {"regla": "RGPD-art-33.1", "articulos": ["RGPD-art-33"]})],
    ]
    services = FakeServices(
        generator=Model(enough=False, script=script), retriever=FakeRetriever([ART33])
    )
    data = _client(services).post("/api/ask", json={"question": "¿Plazo?"}).json()
    assert data["agent"]["rule"] == "RGPD-art-33.1"
    assert [s["tool"] for s in data["agent"]["steps"]] == ["leer", "terminar"]
    assert data["usage"] == {"input_tokens": 105, "output_tokens": 15}  # answer + agent


def test_ask_uses_top_k_from_the_settings_unless_the_request_sets_k():
    articles = [article(f"RGPD-art-{n}") for n in (5, 6, 7)]
    services = FakeServices(generator=Model(), retriever=FakeRetriever(articles))
    services.settings = replace(services.settings, top_k=2, context_check=False)
    client = _client(services)
    assert client.post("/api/ask", json={"question": "¿Qué?"}).json()["initial"] == [
        "RGPD-art-5",
        "RGPD-art-6",
    ]
    assert len(client.post("/api/ask", json={"question": "¿Qué?", "k": 3}).json()["initial"]) == 3


def test_search_returns_the_ranking_and_the_mode_used(client):
    data = client.get("/api/search", params={"q": "plazo", "mode": "dense"}).json()
    assert data["mode"] == "dense"
    assert data["articles"] == [{"id": "RGPD-art-33", "title": "RGPD · RGPD-art-33", "context": ""}]
    assert data["dense"] == ["RGPD-art-33"] and data["keyword"] == [] and data["referenced"] == []
    assert data["timings_ms"] == {"embedding": 1.0, "dense": 2.0}


def test_health_is_200_when_indexed(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["ok"] is True and r.json()["error"] is None


def test_health_is_503_when_the_database_is_empty_or_down():
    for database in (FakeDatabase(model=None), FakeDatabase(down=True)):
        r = _client(FakeServices(database=database)).get("/api/health")
        assert r.status_code == 503
        assert r.json()["ok"] is False and r.json()["error"]


def test_health_is_503_when_the_index_was_built_with_another_model():
    r = _client(FakeServices(database=FakeDatabase(model="other-model"))).get("/api/health")
    assert r.status_code == 503 and "other-model" in r.json()["error"]


def test_openapi_documents_the_response_models():
    services = FakeServices()
    services.settings = replace(services.settings, api_docs=True)
    spec = _client(services).get("/openapi.json").json()
    ask = spec["paths"]["/api/ask"]["post"]["responses"]
    assert ask["200"]["content"]["application/json"]["schema"]["$ref"].endswith("/AskResponse")
    assert {"429", "502", "503", "504"} <= set(ask)
    assert {"AskResponse", "SearchResponse", "HealthResponse"} <= set(spec["components"]["schemas"])


# --------------------------------------------------------------------------- streaming


def _events(client: TestClient, question: str) -> list[dict]:
    """The Server-Sent Events of /api/ask/stream, parsed."""
    events = []
    with client.stream("POST", "/api/ask/stream", json={"question": question}) as r:
        assert r.status_code == 200
        assert r.headers["content-type"].startswith("text/event-stream")
        name = None
        for line in r.iter_lines():
            if line.startswith("event: "):
                name = line[7:]
            elif line.startswith("data: "):
                event = json.loads(line[6:])
                assert event["event"] == name
                events.append(event)
    return events


def _stages(events: list[dict]) -> list[str]:
    return [f"{e['stage']}:{e['state']}" for e in events if e["event"] == "stage"]


def test_stream_reports_each_stage_then_the_result():
    services = FakeServices(generator=Model(), retriever=FakeRetriever([ART33]))
    events = _events(_client(services), "¿Plazo para notificar?")
    assert _stages(events) == [
        "search:running",
        "search:done",
        "check:running",
        "check:done",
        "answer:running",
        "answer:done",
    ]
    assert events[1]["found"] == 1 and events[3]["sufficient"] is True
    assert all(e["ms"] >= 0 for e in events if e.get("state") == "done")
    assert events[-1]["event"] == "result"
    # The result is the same body as /api/ask.
    assert events[-1]["data"]["answer"]["segments"][0]["text"] == "En 72 horas"


def test_stream_includes_the_agent_steps():
    script = [
        [("leer", {"ids": ["RGPD-art-33"]})],
        [("terminar", {"regla": "RGPD-art-33.1", "articulos": ["RGPD-art-33"]})],
    ]
    services = FakeServices(
        generator=Model(enough=False, script=script), retriever=FakeRetriever([ART33])
    )
    events = _events(_client(services), "¿Plazo?")
    assert _stages(events) == [
        "search:running",
        "search:done",
        "check:running",
        "check:done",
        "agent:running",
        "agent:done",
        "answer:running",
        "answer:done",
    ]
    steps = [e for e in events if e["event"] == "agent_step"]
    assert [s["tool"] for s in steps] == ["leer", "terminar"]
    assert next(e for e in events if e.get("stage") == "agent" and e["state"] == "done")[
        "rule"
    ] == ("RGPD-art-33.1")
    assert events[-1]["event"] == "result"


def test_stream_reports_errors_without_internals():
    class Broken(Model):
        def check(self, question, articles):
            raise ModelTimeout("http://10.0.0.1:11434 no respondió")

    services = FakeServices(generator=Broken(), retriever=FakeRetriever([ART33]))
    events = _events(_client(services), "¿Plazo?")
    assert events[-1] == {
        "event": "error",
        "status": 504,
        "detail": "El modelo ha tardado demasiado en responder. Inténtelo de nuevo.",
    }
    assert "10.0.0.1" not in json.dumps(events)


def test_stream_validates_the_question_like_ask():
    r = _client(FakeServices()).post("/api/ask/stream", json={"question": "a\x00b"})
    assert r.status_code == 422


def test_static_font_is_served_and_allowed_by_the_csp():
    client = _client(FakeServices())
    r = client.get("/static/fonts/PublicSans-wght.woff2")
    assert r.status_code == 200 and r.content[:4] == b"wOF2"
    assert "font-src 'self'" in client.get("/").headers["content-security-policy"]


def test_page_assets_are_served_with_their_types():
    client = _client(FakeServices())
    css, js = client.get("/static/style.css"), client.get("/static/main.js")
    assert css.status_code == 200 and css.headers["content-type"].startswith("text/css")
    assert js.status_code == 200 and "javascript" in js.headers["content-type"]
    # Same names in every version: the browser must revalidate instead of keeping an old copy.
    assert css.headers["cache-control"] == js.headers["cache-control"] == "no-cache"
    assert 'url("fonts/PublicSans-wght.woff2")' in css.text  # relative to /static/


# --------------------------------------------------------------------------- limits


def _limited(**limits) -> tuple[FakeServices, TestClient]:
    services = FakeServices(generator=Model(), retriever=FakeRetriever([ART33]))
    services.settings = replace(services.settings, **limits)
    return services, _client(services)


def test_docs_are_off_unless_asked_for(client):
    for path in ("/docs", "/redoc", "/openapi.json"):
        assert client.get(path).status_code == 404


def test_questions_over_the_per_ip_rate_get_429_with_retry_after():
    _, client = _limited(questions_per_minute=2)
    for path in ("/api/ask", "/api/ask/stream"):  # both count towards the same limit
        assert client.post(path, json={"question": "¿Plazo?"}).status_code == 200
    r = client.post("/api/ask", json={"question": "¿Plazo?"})
    assert r.status_code == 429
    assert int(r.headers["retry-after"]) > 0
    assert r.json() == {
        "detail": "Ha hecho demasiadas preguntas en poco tiempo. Inténtelo de nuevo más tarde."
    }
    assert client.post("/api/ask/stream", json={"question": "¿Plazo?"}).status_code == 429


def test_questions_get_503_when_every_slot_is_busy():
    _, client = _limited(max_concurrent_questions=1)
    gate = client.app.state.gate
    gate.slots.acquire()  # another question is running
    r = client.post("/api/ask/stream", json={"question": "¿Plazo?"})
    assert (r.status_code, r.headers["retry-after"]) == (503, "10")
    gate.slots.release()
    assert client.post("/api/ask", json={"question": "¿Plazo?"}).status_code == 200


def test_a_slot_is_freed_after_each_question_even_when_it_fails():
    class Broken(Model):
        def check(self, question, articles):
            raise ModelTimeout("lento")

    services = FakeServices(generator=Broken(), retriever=FakeRetriever([ART33]))
    services.settings = replace(services.settings, max_concurrent_questions=1)
    client = _client(services)
    for path in ("/api/ask", "/api/ask/stream", "/api/ask"):
        r = client.post(path, json={"question": "¿Plazo?"})
        assert r.status_code in (200, 504)  # the stream reports the error inside a 200
    assert client.app.state.gate.slots.acquire(blocking=False)


def test_every_model_response_counts_towards_the_daily_budget():
    class Metered(Model):
        on_usage = None

        def check(self, question, articles):
            self.on_usage(60, 5)  # the API sets on_usage to the budget's counter
            return super().check(question, articles)

        def answer(self, question, articles):
            self.on_usage(100, 10)
            return super().answer(question, articles)

    services = FakeServices(generator=Metered(), retriever=FakeRetriever([ART33]))
    services.settings = replace(services.settings, daily_token_budget=150)
    client = _client(services)
    assert client.post("/api/ask", json={"question": "¿Plazo?"}).status_code == 200
    assert client.app.state.gate.budget.used == 175
    r = client.post("/api/ask", json={"question": "¿Plazo?"})
    assert r.status_code == 503
    assert r.json()["detail"].startswith("El servicio ha alcanzado su límite de uso de hoy")
    assert int(r.headers["retry-after"]) > 0


def test_searches_over_the_per_ip_rate_get_429():
    _, client = _limited(searches_per_minute=2)
    for _ in range(2):
        assert client.get("/api/search", params={"q": "plazo"}).status_code == 200
    r = client.get("/api/search", params={"q": "plazo"})
    assert r.status_code == 429 and "retry-after" in r.headers
