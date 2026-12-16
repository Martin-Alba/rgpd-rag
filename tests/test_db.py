"""The SQL against a real PostgreSQL with pgvector: schema, inserts, searches and reindexing.

Runs only when `TEST_DATABASE_URL` is set (CI starts a pgvector container). Everything happens
in a temporary schema that is dropped at the end, so it never touches the real tables, even
when pointed at the development database:

    TEST_DATABASE_URL=postgresql://rgpd:rgpd@localhost:5433/rgpd uv run pytest tests/test_db.py
"""

import os
import uuid
from urllib.parse import quote

import psycopg
import pytest

from rgpd_rag.corpus.chunking import chunk_corpus
from rgpd_rag.models import Article
from rgpd_rag.search import db
from rgpd_rag.search.db import Database
from rgpd_rag.search.retrieval import Retriever

URL = os.getenv("TEST_DATABASE_URL", "")
pytestmark = pytest.mark.skipif(not URL, reason="TEST_DATABASE_URL is not set")

ARTICLES = [
    Article(
        "RGPD-art-33",
        "RGPD",
        "articulo",
        "33",
        "Artículo 33. Notificación de una violación de la seguridad.",
        "",
        "u",
        ["1. El responsable notificará la violación a la autoridad de control en 72 horas."],
    ),
    Article(
        "RGPD-art-6",
        "RGPD",
        "articulo",
        "6",
        "Artículo 6. Licitud del tratamiento.",
        "",
        "u",
        ["1. El tratamiento solo será lícito si se cumple una de estas condiciones."],
    ),
    Article(
        "LOPDGDD-art-7",
        "LOPDGDD",
        "articulo",
        "7",
        "Artículo 7. Consentimiento de los menores.",
        "",
        "u",
        ["1. Los mayores de catorce años pueden consentir."],
    ),
]
# One axis per article: a query "close to" an article is its axis.
AXIS = {a.id: [1.0 if i == n else 0.0 for i in range(3)] for n, a in enumerate(ARTICLES)}
# Keyword search ignores terms present in more than 10% of the chunks, so a corpus of three
# would ignore everything: recitals about something else make the proportions realistic.
ARTICLES += [
    Article(
        f"RGPD-cons-{n}",
        "RGPD",
        "considerando",
        str(n),
        f"Considerando {n}",
        "",
        "u",
        [f"Texto de relleno sobre la cooperación entre autoridades, número {n}."],
    )
    for n in range(1, 11)
]


class AxisEmbedder:
    def embed_query(self, text: str) -> list[float]:
        return AXIS["RGPD-art-33"] if "notific" in text else AXIS["RGPD-art-6"]


@pytest.fixture
def schema_url():
    """A URL whose connections use a fresh schema (public stays on the path for `vector`)."""
    schema = f"test_{uuid.uuid4().hex[:8]}"
    with psycopg.connect(URL, autocommit=True) as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute(f"CREATE SCHEMA {schema}")
    separator = "&" if "?" in URL else "?"
    yield f"{URL}{separator}options={quote(f'-c search_path={schema},public')}"
    with psycopg.connect(URL, autocommit=True) as conn:
        conn.execute(f"DROP SCHEMA {schema} CASCADE")


def _index(url: str, articles=ARTICLES, model="fake-model") -> None:
    chunks = chunk_corpus(articles)
    vectors = [AXIS.get(c.article_id, [0.0, 0.0, 1.0]) for c in chunks]
    with db.connect(url) as conn:
        db.reindex(conn, articles, chunks, vectors, model)


def test_index_and_search(schema_url):
    _index(schema_url)
    database = Database.open(schema_url, max_size=2)
    try:
        assert database.indexed_model() == "fake-model"
        dense = database.search_dense(AXIS["RGPD-art-6"], 3)
        assert dense[0].article_id == "RGPD-art-6"
        keyword = database.search_keyword("¿En cuántas horas hay que notificar?", 3)
        assert [h.article_id for h in keyword][:1] == ["RGPD-art-33"]
        found = database.get_articles(["RGPD-art-33", "RGPD-art-99"])
        assert list(found) == ["RGPD-art-33"] and found["RGPD-art-33"] == ARTICLES[0]
        assert database.existing_ids(["LOPDGDD-art-7", "RGPD-art-99"]) == ["LOPDGDD-art-7"]

        retriever = Retriever(database, AxisEmbedder())  # type: ignore[arg-type]
        result = retriever.retrieve("¿Plazo para notificar? Y el artículo 7 de la LOPDGDD", 2)
        assert [a.id for a in result.articles] == ["LOPDGDD-art-7", "RGPD-art-33"]
    finally:
        database.close()


def test_a_failed_reindex_keeps_the_previous_index(schema_url):
    _index(schema_url)
    broken = [*ARTICLES, ARTICLES[0]]  # duplicate id: the insert fails after the DROP TABLEs
    with pytest.raises(psycopg.errors.UniqueViolation):
        _index(schema_url, broken, model="new-model")
    database = Database.open(schema_url, max_size=1)
    try:
        assert database.indexed_model() == "fake-model"
        assert len(database.get_articles([a.id for a in ARTICLES])) == len(ARTICLES)
    finally:
        database.close()


def test_an_empty_database_reports_no_index(schema_url):
    database = Database.open(schema_url, max_size=1)
    try:
        assert database.indexed_model() is None
    finally:
        database.close()


@pytest.fixture
def reader_role():
    """The read-only role. Created for the test if the database doesn't have it; dropped after
    the schema fixture (requested after this one, so torn down before it)."""
    with psycopg.connect(URL, autocommit=True) as conn:
        exists = conn.execute(
            "SELECT 1 FROM pg_roles WHERE rolname = %s", (db.READER_ROLE,)
        ).fetchone()
        if not exists:
            conn.execute(f"CREATE ROLE {db.READER_ROLE} NOLOGIN")
    yield db.READER_ROLE
    if not exists:
        with psycopg.connect(URL, autocommit=True) as conn:
            conn.execute(f"DROP ROLE {db.READER_ROLE}")


def test_the_read_only_role_can_search_but_not_change_the_index(reader_role, schema_url):
    _index(schema_url)
    with psycopg.connect(schema_url, autocommit=True) as conn:
        conn.execute(f"SET ROLE {reader_role}")
        assert conn.execute("SELECT count(*) FROM articles").fetchone() == (len(ARTICLES),)
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            conn.execute("DELETE FROM articles")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            conn.execute("DROP TABLE chunks")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            conn.execute("CREATE TABLE intruder (x int)")
