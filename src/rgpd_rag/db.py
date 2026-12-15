"""PostgreSQL + pgvector: un único almacén para vectores, texto completo y metadatos.

- Búsqueda semántica: índice HNSW sobre el embedding (distancia coseno).
- Búsqueda por palabras: tsvector con el diccionario 'spanish' (lematiza y quita stopwords).
- Metadatos: la tabla de artículos permite buscar "el artículo 9 del RGPD" sin pasar por vectores.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from contextlib import contextmanager
from typing import NamedTuple

import psycopg
from pgvector.psycopg import register_vector

from .chunking import Chunk
from .sources import Article


@contextmanager
def connect(database_url: str) -> Iterator[psycopg.Connection]:
    with psycopg.connect(database_url, autocommit=True) as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        register_vector(conn)
        yield conn


def create_schema(conn: psycopg.Connection, dimension: int) -> None:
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
        # Frecuencia de cada lexema (en cuántos fragmentos aparece), para descartar
        # en las consultas los términos que salen en casi todo ("dat", "tratamient").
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
    """Fragmentos más cercanos al vector de la pregunta, en orden."""
    conn.execute("SET hnsw.ef_search = 100")
    rows = conn.execute(
        "SELECT id, article_id, text FROM chunks ORDER BY embedding <=> %s::vector LIMIT %s",
        (vector, limit),
    ).fetchall()
    return [Hit(*r) for r in rows]


MAX_DOC_FREQ = 0.10  # lexemas presentes en más del 10 % de los fragmentos no discriminan


def search_keyword(conn: psycopg.Connection, query: str, limit: int) -> list[Hit]:
    """Búsqueda por palabras.

    - OR entre términos: una pregunta en lenguaje natural casi nunca contiene todas las
      palabras del artículo, así que AND no devuelve casi nada.
    - Sin los términos muy frecuentes: con OR, "datos" o "tratamiento" casan con casi todo
      y el ranking acaba premiando el fragmento más largo.
    - ts_rank con normalización por longitud (flag 1) por la misma razón.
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
