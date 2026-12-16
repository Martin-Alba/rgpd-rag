"""PostgreSQL + pgvector: a single store for vectors, full text and metadata.

- Semantic search: HNSW index on the embedding (cosine distance).
- Keyword search: tsvector with the 'spanish' dictionary (stems and removes stopwords).
- Metadata: the articles table lets us look up "el artículo 9 del RGPD" without vectors.

Reads go through `Database`, a connection pool: each query borrows a connection only while it
runs, so a request doesn't hold one while the model writes the answer (30–60 s with a local
model). Indexing uses a single connection (`connect`), and it's the only place with DDL.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from typing import NamedTuple

import psycopg
from pgvector.psycopg import register_vector
from psycopg import sql
from psycopg_pool import ConnectionPool, PoolTimeout

from rgpd_rag.corpus.chunking import Chunk
from rgpd_rag.errors import DatabaseError
from rgpd_rag.models import Article


def _register_vector(conn: psycopg.Connection) -> None:
    """Teaches psycopg the `vector` type, if the extension exists (not yet before indexing)."""
    with suppress(psycopg.ProgrammingError):
        register_vector(conn)


@contextmanager
def connect(database_url: str) -> Iterator[psycopg.Connection]:
    """A single connection, for indexing."""
    with psycopg.connect(database_url, autocommit=True) as conn:
        _register_vector(conn)
        yield conn


def reindex(
    conn: psycopg.Connection,
    articles: list[Article],
    chunks: list[Chunk],
    vectors: list[list[float]],
    embedding_model: str,
) -> None:
    """Replaces the whole index in one transaction.

    DDL is transactional in PostgreSQL: if anything fails half way, the previous index is
    still there. Readers wait on the table locks for the few seconds it takes, then see the
    new index; they never see an empty one.
    """
    if len(vectors) != len(chunks):
        raise ValueError(f"{len(chunks)} chunks but {len(vectors)} vectors")
    dimension = len(vectors[0]) if vectors else 0
    with conn.transaction():
        create_schema(conn, dimension)
        insert(conn, articles, chunks, vectors, embedding_model)
        grant_reader(conn)


# The API's database user (see docker/postgres/): it can read the index but not change it, so a
# bug or an injection in the API can't alter or delete the legal text.
READER_ROLE = "rgpd_reader"


def grant_reader(conn: psycopg.Connection) -> None:
    """Lets the read-only role, if it exists, read the tables every index creates anew."""
    if conn.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (READER_ROLE,)).fetchone():
        row = conn.execute("SELECT current_schema()").fetchone()
        schema, role = sql.Identifier(row[0] if row else "public"), sql.Identifier(READER_ROLE)
        conn.execute(sql.SQL("GRANT USAGE ON SCHEMA {} TO {}").format(schema, role))
        conn.execute(sql.SQL("GRANT SELECT ON ALL TABLES IN SCHEMA {} TO {}").format(schema, role))


def create_schema(conn: psycopg.Connection, dimension: int) -> None:
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(conn)
    conn.execute(
        f"""
        DROP TABLE IF EXISTS lexeme_stats;
        DROP TABLE IF EXISTS chunks;
        DROP TABLE IF EXISTS articles;
        DROP TABLE IF EXISTS meta;
        CREATE TABLE meta (key text PRIMARY KEY, value text NOT NULL);
        CREATE TABLE articles (
            id text PRIMARY KEY,
            law text NOT NULL,
            kind text NOT NULL,
            number text NOT NULL,
            heading text NOT NULL,
            context text NOT NULL,
            url text NOT NULL,
            paragraphs jsonb NOT NULL
        );
        CREATE INDEX articles_law_number ON articles (law, kind, number);
        CREATE TABLE chunks (
            id serial PRIMARY KEY,
            article_id text NOT NULL REFERENCES articles(id),
            position int NOT NULL,
            text text NOT NULL,
            embedding vector({dimension}) NOT NULL,
            tsv tsvector GENERATED ALWAYS AS (to_tsvector('spanish', text)) STORED
        );
        CREATE INDEX chunks_embedding ON chunks USING hnsw (embedding vector_cosine_ops);
        CREATE INDEX chunks_tsv ON chunks USING gin (tsv);
        """
    )


def insert(
    conn: psycopg.Connection,
    articles: list[Article],
    chunks: list[Chunk],
    vectors: list[list[float]],
    embedding_model: str,
) -> None:
    with conn.transaction(), conn.cursor() as cur:
        cur.executemany(
            "INSERT INTO articles VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            [
                (
                    a.id,
                    a.law,
                    a.kind,
                    a.number,
                    a.heading,
                    a.context,
                    a.url,
                    json.dumps(a.paragraphs, ensure_ascii=False),
                )
                for a in articles
            ],
        )
        cur.executemany(
            "INSERT INTO chunks (article_id, position, text, embedding) VALUES (%s, %s, %s, %s)",
            [(c.article_id, c.position, c.text, v) for c, v in zip(chunks, vectors, strict=True)],
        )
        cur.execute("INSERT INTO meta VALUES ('embedding_model', %s)", (embedding_model,))
        # Frequency of each lexeme (how many chunks it appears in), to drop terms that appear
        # almost everywhere ("dat", "tratamient") from queries.
        cur.execute(
            "CREATE TABLE lexeme_stats AS SELECT word, ndoc FROM ts_stat('SELECT tsv FROM chunks')"
        )
        cur.execute("CREATE UNIQUE INDEX lexeme_stats_word ON lexeme_stats (word)")


def indexed_model(conn: psycopg.Connection) -> str | None:
    try:
        row = conn.execute("SELECT value FROM meta WHERE key = 'embedding_model'").fetchone()
    except psycopg.errors.UndefinedTable:
        return None
    return row[0] if row else None


class Hit(NamedTuple):
    chunk_id: int
    article_id: str
    text: str


def search_dense(conn: psycopg.Connection, vector: list[float], limit: int) -> list[Hit]:
    """Chunks closest to the question vector, in order."""
    conn.execute("SET hnsw.ef_search = 100")
    rows = conn.execute(
        "SELECT id, article_id, text FROM chunks ORDER BY embedding <=> %s::vector LIMIT %s",
        (vector, limit),
    ).fetchall()
    return [Hit(*r) for r in rows]


MAX_DOC_FREQ = 0.10  # lexemes found in more than 10% of chunks don't discriminate


def search_keyword(conn: psycopg.Connection, query: str, limit: int) -> list[Hit]:
    """Keyword search.

    - OR between terms: a natural-language question almost never contains every word of the
      article, so AND returns almost nothing.
    - Without very frequent terms: with OR, "datos" or "tratamiento" match almost everything
      and the ranking ends up rewarding the longest chunk.
    - ts_rank with length normalization (flag 1) for the same reason.
    """
    rows = conn.execute(
        """
        WITH ql AS (
            SELECT DISTINCT lexeme FROM unnest(to_tsvector('spanish', %(q)s))
        ),
        kept AS (
            SELECT ql.lexeme FROM ql JOIN lexeme_stats s ON s.word = ql.lexeme
            WHERE s.ndoc <= %(max_df)s * (SELECT count(*) FROM chunks)
        ),
        q AS (
            SELECT to_tsquery('simple', string_agg(quote_literal(lexeme), ' | ')) AS query
            FROM kept
        )
        SELECT id, article_id, text
        FROM chunks, q
        WHERE q.query IS NOT NULL AND tsv @@ q.query
        ORDER BY ts_rank(tsv, q.query, 1) DESC
        LIMIT %(limit)s
        """,
        {"q": query, "max_df": MAX_DOC_FREQ, "limit": limit},
    ).fetchall()
    return [Hit(*r) for r in rows]


def get_articles(conn: psycopg.Connection, ids: list[str]) -> dict[str, Article]:
    if not ids:
        return {}
    rows = conn.execute(
        "SELECT id, law, kind, number, heading, context, url, paragraphs "
        "FROM articles WHERE id = ANY(%s)",
        (ids,),
    ).fetchall()
    return {
        r[0]: Article(
            id=r[0],
            law=r[1],
            kind=r[2],
            number=r[3],
            heading=r[4],
            context=r[5],
            url=r[6],
            paragraphs=r[7],
        )
        for r in rows
    }


def existing_ids(conn: psycopg.Connection, ids: list[str]) -> list[str]:
    if not ids:
        return []
    rows = conn.execute("SELECT id FROM articles WHERE id = ANY(%s)", (ids,)).fetchall()
    found = {r[0] for r in rows}
    return [i for i in ids if i in found]


class Database:
    """Read access to the indexed corpus, through a connection pool."""

    def __init__(self, pool: ConnectionPool):
        self.pool = pool

    @classmethod
    def open(cls, database_url: str, max_size: int = 10, timeout: float = 10) -> Database:
        pool = ConnectionPool(
            database_url,
            min_size=1,
            max_size=max_size,
            kwargs={"autocommit": True},
            configure=_register_vector,
            # Checked when borrowed: after a PostgreSQL restart, broken connections are
            # replaced instead of failing the next query.
            check=ConnectionPool.check_connection,
            open=False,
        )
        pool.open()
        try:
            pool.wait(timeout)
        except PoolTimeout as e:
            pool.close()
            raise DatabaseError(
                "No se puede conectar con la base de datos (DATABASE_URL). ¿Está en marcha? "
                "Con Docker: docker compose up -d"
            ) from e
        return cls(pool)

    def close(self) -> None:
        self.pool.close()

    @contextmanager
    def connection(self) -> Iterator[psycopg.Connection]:
        try:
            with self.pool.connection() as conn:
                yield conn
        except (psycopg.OperationalError, PoolTimeout) as e:
            raise DatabaseError("Error de conexión con la base de datos.") from e

    def indexed_model(self) -> str | None:
        with self.connection() as conn:
            return indexed_model(conn)

    def search_dense(self, vector: list[float], limit: int) -> list[Hit]:
        with self.connection() as conn:
            return search_dense(conn, vector, limit)

    def search_keyword(self, query: str, limit: int) -> list[Hit]:
        with self.connection() as conn:
            return search_keyword(conn, query, limit)

    def get_articles(self, ids: list[str]) -> dict[str, Article]:
        with self.connection() as conn:
            return get_articles(conn, ids)

    def existing_ids(self, ids: list[str]) -> list[str]:
        with self.connection() as conn:
            return existing_ids(conn, ids)
