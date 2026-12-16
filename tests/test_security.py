"""Regression tests for the attacks from the local security run (README, "Security").

They use FastAPI's test client, with no database, models or key: everything checked here
happens before retrieval, or with the pipeline replaced by a fake.
"""

import base64
import hashlib
import logging
import re
from contextlib import nullcontext

import pytest
from fastapi.testclient import TestClient

from rgpd_rag import api, db
from rgpd_rag.generation import Answer, GenerationError, Segment
from rgpd_rag.library import Library
from rgpd_rag.pipeline import Response
from rgpd_rag.security import MAX_BODY_BYTES, clean_text

INTERNAL_URL = "http://10.20.30.40:11434/v1"


@pytest.fixture
def client():
    return TestClient(api.app, base_url="http://127.0.0.1")


@pytest.fixture
def fake_pipeline(monkeypatch):
    """Replaces the database, retrieval and generation; records the questions received."""
    calls = []
    monkeypatch.setattr(api.db, "connect", lambda url: nullcontext(None))
    monkeypatch.setattr(api, "_retriever", lambda conn: None)
    monkeypatch.setattr(api, "_generator", lambda: None)

    def respond(question, *args, **kwargs):
        calls.append(question)
        return Response(Answer([Segment("Respuesta.")], "fake"), [], [])

    monkeypatch.setattr(api, "respond", respond)
    return calls


# --------------------------------------------------------------------------- Host header


def test_unknown_host_is_rejected():
    # DNS rebinding: a malicious site resolves its own name to 127.0.0.1 and talks to the API.
    evil = TestClient(api.app, base_url="http://attacker.example")
    assert evil.get("/").status_code == 400
    assert evil.post("/api/ask", json={"question": "¿Qué es un dato?"}).status_code == 400


@pytest.mark.parametrize("host", ["127.0.0.1", "localhost", "[::1]"])
def test_local_hosts_are_accepted(host):
    assert TestClient(api.app, base_url=f"http://{host}:8000").get("/").status_code == 200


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


def test_library_cleans_model_and_mcp_input(monkeypatch):
    queries, read_ids = [], []

    class Retriever:
        conn = None

        def retrieve(self, query, k, mode):
            queries.append(query)

            class Result:
                articles = []

            return Result()

    def get_articles(conn, ids):
        read_ids.extend(ids)
        return {}

    monkeypatch.setattr(db, "get_articles", get_articles)
    library = Library(Retriever())
    library.search("datos\x00 de salud")
    library.read(["RGPD-art-6\x00", "../../etc/passwd"])
    assert queries == ["datos de salud"]
    assert "RGPD-art-6" in read_ids
    assert all("\x00" not in i for i in read_ids)
    assert clean_text("a\tb\nc\x00d\x7f") == "a\tb\ncd"


# --------------------------------------------------------------------------- errors


def test_generation_errors_do_not_leak_internals(client, monkeypatch, caplog):
    monkeypatch.setattr(api.db, "connect", lambda url: nullcontext(None))
    monkeypatch.setattr(api, "_retriever", lambda conn: None)
    monkeypatch.setattr(api, "_generator", lambda: None)

    def respond(*args, **kwargs):
        raise GenerationError(f"No se pudo conectar con {INTERNAL_URL}. ¿Está en marcha?")

    monkeypatch.setattr(api, "respond", respond)
    with caplog.at_level(logging.WARNING, logger="rgpd_rag.api"):
        r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == 502
    assert r.json() == {"detail": api.DEFAULT_ERROR}
    assert "10.20.30.40" not in r.text
    assert INTERNAL_URL in caplog.text  # the operator still sees the cause


@pytest.mark.parametrize("status", [429, 503, 504])
def test_known_error_statuses_get_their_own_message(client, monkeypatch, status):
    monkeypatch.setattr(api.db, "connect", lambda url: nullcontext(None))
    monkeypatch.setattr(api, "_retriever", lambda conn: None)
    monkeypatch.setattr(api, "_generator", lambda: None)

    def respond(*args, **kwargs):
        raise GenerationError(f"detalle interno {INTERNAL_URL}", status)

    monkeypatch.setattr(api, "respond", respond)
    r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == status
    assert r.json() == {"detail": api.PUBLIC_ERRORS[status]}


# --------------------------------------------------------------------------- headers and page


def _sha256(text: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode() + "'"


def test_page_has_a_csp_that_allows_only_its_own_inline_code(client):
    r = client.get("/")
    csp = r.headers["content-security-policy"]
    script = re.search(r"<script>(.*?)</script>", r.text, re.S).group(1)
    style = re.search(r"<style>(.*?)</style>", r.text, re.S).group(1)
    assert f"script-src {_sha256(script)};" in csp
    assert f"style-src {_sha256(style)};" in csp
    assert "unsafe-inline" not in csp
    assert "default-src 'none'" in csp
    assert "frame-ancestors 'none'" in csp


@pytest.mark.parametrize("path", ["/", "/api/search?q=x", "/does-not-exist"])
def test_security_headers_on_every_response(client, path):
    r = client.get(path)
    assert r.headers["x-content-type-options"] == "nosniff"
    assert r.headers["x-frame-options"] == "DENY"
    assert r.headers["referrer-policy"] == "no-referrer"


def test_page_only_links_to_the_boe(client):
    # The sources' URLs come from the database; a javascript: URL must not become a link.
    html = client.get("/").text
    assert "BOE_URL.test(s.url)" in html
    assert 'href="${esc(s.url)}"' in html


def test_unhandled_errors_still_get_security_headers_and_no_internals(monkeypatch):
    # Starlette's own 500 is built outside the middleware stack, without these headers.
    monkeypatch.setattr(api.db, "connect", lambda url: nullcontext(None))
    monkeypatch.setattr(api, "_retriever", lambda conn: None)
    monkeypatch.setattr(api, "_generator", lambda: None)

    def respond(*args, **kwargs):
        raise KeyError("secret internal detail")

    monkeypatch.setattr(api, "respond", respond)
    client = TestClient(api.app, base_url="http://127.0.0.1", raise_server_exceptions=False)
    r = client.post("/api/ask", json={"question": "¿Qué es un dato personal?"})
    assert r.status_code == 500
    assert r.json() == {"detail": "Error interno del servidor."}
    assert r.headers["x-content-type-options"] == "nosniff"
    assert "secret" not in r.text
