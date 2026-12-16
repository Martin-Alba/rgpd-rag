"""Regression tests for the attacks from the local security run (docs/security.md).

They use FastAPI's test client on fake services (conftest.py), with no database, models or
key: everything checked here happens before retrieval, or with the pipeline replaced by a fake.
"""

import base64
import hashlib
import logging
import re
from dataclasses import replace

import pytest
from fastapi.testclient import TestClient

from rgpd_rag.answering.pipeline import Response
from rgpd_rag.api import app as api_app
from rgpd_rag.api.app import create_app
from rgpd_rag.api.security import MAX_BODY_BYTES
from rgpd_rag.errors import (
    ConfigError,
    GenerationError,
    ModelTimeout,
    ModelUnavailable,
    RateLimited,
)
from rgpd_rag.models import Answer, Citation, Segment
from rgpd_rag.search.library import Library
from rgpd_rag.search.retrieval import RetrievalResult
from rgpd_rag.text import clean_text

from .conftest import FakeRetriever, FakeServices, article


class _LimitModel:
    """A fast fake that always answers, for the rate-limit tests."""

    model = "fake"
    on_usage = None

    def check(self, question, articles):
        return "REGLA: [RGPD-art-33.1]\nSUFICIENTE: sí"

    def answer(self, question, articles):
        a = articles[0]
        return Answer([Segment("ok", [Citation(a.id, a.title, a.paragraphs[0], 0, 1)])], self.model)


def _limit_client(services):
    return TestClient(create_app(services=services), base_url="http://127.0.0.1")


INTERNAL_URL = "http://10.20.30.40:11434/v1"


@pytest.fixture
def fake_pipeline(monkeypatch):
    """Replaces the pipeline; records the questions received."""
    calls = []

    def respond(question, *args, **kwargs):
        calls.append(question)
        return Response(Answer([Segment("Respuesta.")], "fake"), [], [])

    monkeypatch.setattr(api_app, "respond", respond)
    return calls


# --------------------------------------------------------------------------- Host header


def test_unknown_host_is_rejected():
    # DNS rebinding: a malicious site resolves its own name to 127.0.0.1 and talks to the API.
    evil = TestClient(create_app(services=FakeServices()), base_url="http://attacker.example")
    assert evil.get("/").status_code == 400
    assert evil.post("/api/ask", json={"question": "¿Qué es un dato?"}).status_code == 400


@pytest.mark.parametrize("host", ["127.0.0.1", "localhost", "[::1]"])
def test_local_hosts_are_accepted(host):
    client = TestClient(create_app(services=FakeServices()), base_url=f"http://{host}:8000")
    assert client.get("/").status_code == 200


# --------------------------------------------------------------------------- body size


def test_large_body_is_rejected(client, fake_pipeline):
    body = '{"question": "' + "a" * MAX_BODY_BYTES + '"}'
    r = client.post("/api/ask", content=body, headers={"content-type": "application/json"})
    assert r.status_code == 413
    assert fake_pipeline == []


def test_large_chunked_body_without_length_is_rejected(client, fake_pipeline):
    def chunks():
        yield b'{"question": "'
        for _ in range(20):
            yield b"a" * 1024
        yield b'"}'

    r = client.post("/api/ask", content=chunks(), headers={"content-type": "application/json"})
    assert r.status_code == 413
    assert fake_pipeline == []


def test_normal_body_still_reaches_the_pipeline(client, fake_pipeline):
    r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?\nGracias"})
    assert r.status_code == 200
    assert fake_pipeline == ["¿Qué es un dato personal?\nGracias"]


# --------------------------------------------------------------------------- input


@pytest.mark.parametrize("bad", ["abc\x00def", "dato\x07personal", "dato\x1bpersonal"])
def test_control_characters_are_rejected(client, fake_pipeline, bad):
    assert client.post("/api/ask", json={"question": bad}).status_code == 422
    assert client.get("/api/search", params={"q": bad}).status_code == 422
    assert fake_pipeline == []


def test_validation_errors_do_not_echo_the_input(client):
    long_question = "pregunta-larga-" * 50
    r = client.post("/api/ask", json={"question": long_question})
    assert r.status_code == 422
    assert long_question not in r.text
    data = r.json()
    assert data["detail"] == "La petición no es válida."
    assert data["errors"][0]["loc"] == ["body", "question"]


def test_cross_site_text_plain_post_is_not_parsed(client, fake_pipeline):
    # A <form> on another site can send text/plain without a CORS preflight.
    r = client.post(
        "/api/ask",
        content='{"question": "¿Qué es un dato personal?"}',
        headers={"content-type": "text/plain", "origin": "https://evil.example"},
    )
    assert r.status_code == 422
    assert fake_pipeline == []
    assert "access-control-allow-origin" not in r.headers


def test_library_cleans_model_and_mcp_input():
    queries, read_ids = [], []

    class Retriever:
        def retrieve(self, query, k, mode):
            queries.append(query)

            return RetrievalResult(ranking=[])

        def get_articles(self, ids):
            read_ids.extend(ids)
            return {}

    library = Library(Retriever())  # type: ignore[arg-type]
    library.search("datos\x00 de salud")
    library.read(["RGPD-art-6\x00", "../../etc/passwd"])
    assert queries == ["datos de salud"]
    assert "RGPD-art-6" in read_ids
    assert all("\x00" not in i for i in read_ids)
    assert clean_text("a\tb\nc\x00d\x7f") == "a\tb\ncd"


# --------------------------------------------------------------------------- errors


def test_generation_errors_do_not_leak_internals(client, monkeypatch, caplog):
    def respond(*args, **kwargs):
        raise GenerationError(f"No se pudo conectar con {INTERNAL_URL}. ¿Está en marcha?")

    monkeypatch.setattr(api_app, "respond", respond)
    with caplog.at_level(logging.WARNING, logger="rgpd_rag.api.app"):
        r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == 502
    assert r.json() == {"detail": api_app.DEFAULT_ERROR}
    assert "10.20.30.40" not in r.text
    assert INTERNAL_URL in caplog.text  # the operator still sees the cause


@pytest.mark.parametrize(
    ("error", "status"),
    [(RateLimited, 429), (ModelUnavailable, 503), (ConfigError, 503), (ModelTimeout, 504)],
)
def test_known_errors_get_their_own_status_and_message(client, monkeypatch, error, status):
    def respond(*args, **kwargs):
        raise error(f"detalle interno {INTERNAL_URL}")

    monkeypatch.setattr(api_app, "respond", respond)
    r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == status
    assert r.json() == {"detail": api_app.PUBLIC_ERRORS[status]}


# --------------------------------------------------------------------------- headers and page


def _sha256(text: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode() + "'"


def test_page_has_a_csp_that_allows_only_its_own_code(client):
    r = client.get("/")
    csp = r.headers["content-security-policy"]
    # Scripts and styles from this server; the one inline script (the theme) by its hash.
    scripts = re.findall(r"<script>(.*?)</script>", r.text, re.S)
    assert len(scripts) == 1 and "<style>" not in r.text
    assert f"script-src 'self' {_sha256(scripts[0])};" in csp
    assert "style-src 'self';" in csp
    # Everything the page loads is its own: no other host, no protocol-relative URL.
    loaded = re.findall(r'<(?:script|link)\b[^>]*\b(?:src|href)="([^"]*)"', r.text)
    assert sorted(loaded) == ["/static/main.js", "/static/style.css"]
    assert "unsafe-inline" not in csp
    assert "default-src 'none'" in csp
    assert "frame-ancestors 'none'" in csp


@pytest.mark.parametrize("path", ["/", "/api/search?q=x", "/does-not-exist"])
def test_security_headers_on_every_response(client, path):
    r = client.get(path)
    assert r.headers["x-content-type-options"] == "nosniff"
    assert r.headers["x-frame-options"] == "DENY"
    assert r.headers["referrer-policy"] == "no-referrer"
    assert r.headers["strict-transport-security"].startswith("max-age=")
    assert "camera=()" in r.headers["permissions-policy"]
    assert r.headers["cross-origin-opener-policy"] == "same-origin"
    assert r.headers["cross-origin-resource-policy"] == "same-origin"


def test_page_only_links_to_the_boe(client):
    # The sources' URLs come from the database; a javascript: URL must not become a link.
    script = client.get("/static/main.js").text
    assert "BOE_URL.test(s.url)" in script
    assert 'href="${esc(s.url)}"' in script


def test_unhandled_errors_still_get_security_headers_and_no_internals(monkeypatch):
    # Starlette's own 500 is built outside the middleware stack, without these headers.
    def respond(*args, **kwargs):
        raise KeyError("secret internal detail")

    monkeypatch.setattr(api_app, "respond", respond)
    app = create_app(services=FakeServices())
    client = TestClient(app, base_url="http://127.0.0.1", raise_server_exceptions=False)
    r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == 500
    assert r.json() == {"detail": "Error interno del servidor."}
    assert r.headers["x-content-type-options"] == "nosniff"
    assert "secret" not in r.text


def test_questions_are_not_written_to_the_logs(client, fake_pipeline, caplog):
    question = "¿Puede mi empresa leer el correo de Ana García?"
    with caplog.at_level(logging.DEBUG):
        client.post("/api/ask", json={"question": question})
        client.get("/api/search", params={"q": question})
    assert "Ana García" not in caplog.text


def test_access_log_drops_query_strings():
    from rgpd_rag.api.app import _NoQueryStrings

    record = logging.LogRecord(
        "uvicorn.access",
        logging.INFO,
        "",
        0,
        '%s - "%s %s HTTP/%s" %d',
        ("1.2.3.4:5", "GET", "/api/search?q=datos+de+Ana", "1.1", 200),
        None,
    )
    _NoQueryStrings().filter(record)
    assert record.getMessage() == '1.2.3.4:5 - "GET /api/search HTTP/1.1" 200'


def test_page_says_where_questions_go(client):
    script = client.get("/static/main.js").text
    assert 'fetch("/api/health")' in script
    assert "a la API de Claude (Anthropic)" in script
    assert "no guarda las preguntas" in script
    assert '<span id="privacy">' in client.get("/").text


ART33 = article("RGPD-art-33", "1. En 72 horas.")


def _ask(client, ip=None):
    headers = {"x-forwarded-for": ip} if ip else {}
    return client.post("/api/ask", json={"question": "¿Plazo?"}, headers=headers)


def test_forged_x_forwarded_for_cannot_bypass_the_per_ip_limit():
    # No trusted proxy configured (the default): every request keys on the real peer, so
    # rotating X-Forwarded-For doesn't look like different clients.
    services = FakeServices(generator=_LimitModel(), retriever=FakeRetriever([ART33]))
    services.settings = replace(services.settings, questions_per_minute=2, trusted_proxies=())
    client = _limit_client(services)
    assert _ask(client, "1.1.1.1").status_code == 200
    assert _ask(client, "2.2.2.2").status_code == 200
    assert _ask(client, "3.3.3.3").status_code == 429  # same peer, header ignored


def test_x_forwarded_for_is_used_only_from_a_trusted_proxy():
    services = FakeServices(generator=_LimitModel(), retriever=FakeRetriever([ART33]))
    # TestClient's peer is 'testclient'; treat it as the proxy so the header is honoured.
    services.settings = replace(
        services.settings, questions_per_minute=1, trusted_proxies=("testclient",)
    )
    client = _limit_client(services)
    assert _ask(client, "9.9.9.9").status_code == 200
    assert _ask(client, "8.8.8.8").status_code == 200  # a different visitor gets its own budget
    assert _ask(client, "9.9.9.9").status_code == 429  # the first visitor is now over the limit
    # A forged chain: the proxy appends the real client, which is the rightmost non-proxy hop.
    assert _ask(client, "1.2.3.4, 8.8.8.8").status_code == 429
