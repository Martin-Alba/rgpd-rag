"""Recuperación de artículos: por palabras, semántica, híbrida, con reranker y por referencia.

- **Por palabras** acierta con términos exactos que el modelo de embeddings diluye
  ("72 horas", "videovigilancia", "Lista Robinson").
- **Semántica** encuentra artículos que dicen lo mismo con otras palabras
  ("nos han hackeado" → notificación de una violación de la seguridad).
- **Híbrida** fusiona las dos con Reciprocal Rank Fusion: solo usa posiciones, así que no hace
  falta calibrar una puntuación contra la otra.
- **Reranker**: junta los candidatos de los dos buscadores y los reordena con un
  cross-encoder (ver reranking.py).
- **Referencia explícita**: si la pregunta nombra "el artículo 9 del RGPD", ese artículo se
  busca por metadatos y va primero. Un vector no distingue bien el 9 del 19.

Los buscadores devuelven fragmentos; un artículo hereda la posición de su mejor fragmento.
"""

from __future__ import annotations

import re
import time
from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import Literal

import psycopg

from . import db
from .embeddings import Embedder
from .reranking import Reranker
from .sources import Article

Mode = Literal["keyword", "dense", "hybrid", "rerank"]
RRF_K = 60
CANDIDATES = 40  # fragmentos que se piden a cada buscador
RERANK_CANDIDATES = 20  # de cada buscador, para el cross-encoder


def dedupe(ids: Iterable[str]) -> list[str]:
    """Quita repetidos conservando la primera aparición."""
    return list(dict.fromkeys(ids))


def rrf(rankings: list[list[str]], k: int = RRF_K) -> list[str]:
    """Reciprocal Rank Fusion: score(d) = Σ 1 / (k + posición de d) en cada ranking."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for position, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + position)
    return sorted(scores, key=lambda d: (-scores[d], d))


def best_per_article(hits: list[db.Hit], scores: list[float]) -> list[str]:
    """Ordena artículos por la mejor puntuación de cualquiera de sus fragmentos."""
    best: dict[str, float] = {}
    for hit, score in zip(hits, scores, strict=True):
        best[hit.article_id] = max(score, best.get(hit.article_id, float("-inf")))
    return sorted(best, key=lambda a: (-best[a], a))


_ART = re.compile(
    r"\b(?:art[íi]culos?|arts?\.)\s+(\d{1,3})(?:\.\d+)?(?:\s*(?:,|y|e)\s*(\d{1,3}))?",
    re.IGNORECASE,
)
_RECITAL = re.compile(r"\bconsiderandos?\s+(\d{1,3})", re.IGNORECASE)
_LAWS = {
    "LOPDGDD": re.compile(r"\bLOPD(?:GDD)?\b|ley org[áa]nica(?: 3/2018)?", re.IGNORECASE),
    "RGPD": re.compile(r"\bRGPD\b|\bGDPR\b|\breglamento\b|2016/679", re.IGNORECASE),
}


def referenced_ids(question: str) -> list[str]:
    """Ids de artículos o considerandos citados de forma explícita en la pregunta."""
    laws_at = sorted((m.start(), law) for law, rx in _LAWS.items() for m in rx.finditer(question))
    ids: list[str] = []
    for m in _ART.finditer(question):
        after = [law for pos, law in laws_at if 0 <= pos - m.end() <= 40]
        before = [law for pos, law in laws_at if pos < m.start()]
        laws = after[:1] or before[-1:] or ["RGPD", "LOPDGDD"]
        for number in filter(None, m.groups()):
            ids += [f"{law}-art-{int(number)}" for law in laws]
    ids += [f"RGPD-cons-{int(n)}" for n in _RECITAL.findall(question)]
    return dedupe(ids)


@dataclass
class RetrievalResult:
    ranking: list[str]  # ids de artículo, del más al menos relevante
    articles: list[Article] = field(default_factory=list)
    referenced: list[str] = field(default_factory=list)
    dense: list[str] = field(default_factory=list)
    keyword: list[str] = field(default_factory=list)
    timings_ms: dict[str, float] = field(default_factory=dict)


class Retriever:
    def __init__(
        self, conn: psycopg.Connection, embedder: Embedder, reranker: Reranker | None = None
    ):
        self.conn = conn
        self.embedder = embedder
        self.reranker = reranker

    def rank(
        self, question: str, mode: Mode = "dense", use_references: bool = True
    ) -> RetrievalResult:
        """Ordena artículos sin cargarlos (lo usa también la evaluación)."""
        if mode == "rerank" and self.reranker is None:
            mode = "hybrid"
        timings: dict[str, float] = {}

        def timed(name, fn, *args):
            t = time.perf_counter()
            out = fn(*args)
            timings[name] = (time.perf_counter() - t) * 1000
            return out

        dense_hits: list[db.Hit] = []
        keyword_hits: list[db.Hit] = []
        if mode != "keyword":
            vector = timed("embedding", self.embedder.embed_query, question)
            dense_hits = timed("dense", db.search_dense, self.conn, vector, CANDIDATES)
        if mode != "dense":
            keyword_hits = timed("keyword", db.search_keyword, self.conn, question, CANDIDATES)

        dense = dedupe(h.article_id for h in dense_hits)
        keyword = dedupe(h.article_id for h in keyword_hits)
        if mode == "dense":
            ranking = dense
        elif mode == "keyword":
            ranking = keyword
        elif mode == "hybrid":
            ranking = rrf([dense, keyword])
        else:
            pool = list(
                {
                    h.chunk_id: h
                    for h in [*dense_hits[:RERANK_CANDIDATES], *keyword_hits[:RERANK_CANDIDATES]]
                }.values()
            )
            scores = timed("rerank", self.reranker.scores, question, [h.text for h in pool])
            ranking = best_per_article(pool, scores)

        referenced = db.existing_ids(self.conn, referenced_ids(question)) if use_references else []
        return RetrievalResult(
            ranking=dedupe([*referenced, *ranking]),
            referenced=referenced,
            dense=dense,
            keyword=keyword,
            timings_ms=timings,
        )

    def retrieve(self, question: str, k: int, mode: Mode = "dense") -> RetrievalResult:
        result = self.rank(question, mode)
        top = result.ranking[:k]
        by_id = db.get_articles(self.conn, top)
        result.articles = [by_id[i] for i in top if i in by_id]
        return result
