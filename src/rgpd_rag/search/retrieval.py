"""Article retrieval: keyword, semantic, hybrid, with a reranker, and by reference.

- **Keyword** gets exact terms right that the embedding model dilutes
  ("72 horas", "videovigilancia", "Lista Robinson").
- **Semantic** finds articles that say the same thing in other words
  ("nos han hackeado" → notification of a personal data breach).
- **Hybrid** merges both with Reciprocal Rank Fusion: it only uses positions, so there is no
  need to calibrate one score against the other.
- **Reranker**: pools the candidates from both retrievers and reorders them with a
  cross-encoder (see reranking.py).
- **Explicit reference**: if the question names "el artículo 9 del RGPD", that article is
  looked up by metadata and goes first. A vector can't tell 9 from 19 reliably.

Retrievers return chunks; an article inherits the position of its best chunk.
"""

from __future__ import annotations

import re
import time
from collections.abc import Iterable
from dataclasses import dataclass, field

from rgpd_rag.config import RetrievalMode
from rgpd_rag.models import Article
from rgpd_rag.search.db import Database, Hit
from rgpd_rag.search.embeddings import Embedder
from rgpd_rag.search.reranking import Reranker

RRF_K = 60
CANDIDATES = 40  # chunks requested from each retriever
RERANK_CANDIDATES = 20  # from each retriever, for the cross-encoder


def dedupe(ids: Iterable[str]) -> list[str]:
    """Removes duplicates, keeping the first occurrence."""
    return list(dict.fromkeys(ids))


def rrf(rankings: list[list[str]], k: int = RRF_K) -> list[str]:
    """Reciprocal Rank Fusion: score(d) = Σ 1 / (k + position of d) in each ranking."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for position, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + position)
    return sorted(scores, key=lambda d: (-scores[d], d))


def best_per_article(hits: list[Hit], scores: list[float]) -> list[str]:
    """Sorts articles by the best score of any of their chunks."""
    best: dict[str, float] = {}
    for hit, score in zip(hits, scores, strict=True):
        best[hit.article_id] = max(score, best.get(hit.article_id, float("-inf")))
    return sorted(best, key=lambda a: (-best[a], a))


# "artículo 9", "art.9", "arts. 6 y 7", "artículos 6, 7 y 9", "artículo 53 bis", "art. 6.1"
_NUMBER = r"\d{1,3}(?!\d)(?:\.\d+)?(?:\s+(?:bis|ter|quater)\b)?"
_ART = re.compile(
    rf"\b(?:art[íi]culos?|arts?\.?)\s*({_NUMBER}(?:\s*(?:,|y|e)\s*{_NUMBER})*)",
    re.IGNORECASE,
)
_ART_ITEM = re.compile(r"(\d{1,3})(?:\.\d+)?(?:\s+(bis|ter|quater)\b)?", re.IGNORECASE)
_RECITAL = re.compile(r"\bconsiderandos?\s+(\d{1,3})", re.IGNORECASE)
_LAWS = {
    "LOPDGDD": re.compile(r"\bLOPD(?:GDD)?\b|ley org[áa]nica(?: 3/2018)?", re.IGNORECASE),
    "RGPD": re.compile(r"\bRGPD\b|\bGDPR\b|\breglamento\b|2016/679", re.IGNORECASE),
}


def referenced_ids(question: str) -> list[str]:
    """Ids of articles or recitals the question cites explicitly."""
    laws_at = sorted((m.start(), law) for law, rx in _LAWS.items() for m in rx.finditer(question))
    ids: list[str] = []
    for m in _ART.finditer(question):
        after = [law for pos, law in laws_at if 0 <= pos - m.end() <= 40]
        before = [law for pos, law in laws_at if pos < m.start()]
        laws = after[:1] or before[-1:] or ["RGPD", "LOPDGDD"]
        for number, suffix in _ART_ITEM.findall(m.group(1)):
            suffix = f"-{suffix.lower()}" if suffix else ""
            ids += [f"{law}-art-{int(number)}{suffix}" for law in laws]
    ids += [f"RGPD-cons-{int(n)}" for n in _RECITAL.findall(question)]
    return dedupe(ids)


@dataclass
class RetrievalResult:
    ranking: list[str]  # article ids, from most to least relevant
    articles: list[Article] = field(default_factory=list)
    referenced: list[str] = field(default_factory=list)
    dense: list[str] = field(default_factory=list)
    keyword: list[str] = field(default_factory=list)
    timings_ms: dict[str, float] = field(default_factory=dict)
    mode: RetrievalMode = "dense"  # the mode actually used (rerank falls back to hybrid)


class Retriever:
    def __init__(self, database: Database, embedder: Embedder, reranker: Reranker | None = None):
        self.database = database
        self.embedder = embedder
        self.reranker = reranker

    def rank(
        self, question: str, mode: RetrievalMode = "dense", use_references: bool = True
    ) -> RetrievalResult:
        """Ranks articles without loading them (also used by the evaluation)."""
        if mode == "rerank" and self.reranker is None:
            mode = "hybrid"
        timings: dict[str, float] = {}

        def timed(name, fn, *args):
            t = time.perf_counter()
            out = fn(*args)
            timings[name] = (time.perf_counter() - t) * 1000
            return out

        dense_hits: list[Hit] = []
        keyword_hits: list[Hit] = []
        if mode != "keyword":
            vector = timed("embedding", self.embedder.embed_query, question)
            dense_hits = timed("dense", self.database.search_dense, vector, CANDIDATES)
        if mode != "dense":
            keyword_hits = timed("keyword", self.database.search_keyword, question, CANDIDATES)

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
            assert self.reranker is not None  # without one, the mode fell back to hybrid above
            scores = timed("rerank", self.reranker.scores, question, [h.text for h in pool])
            ranking = best_per_article(pool, scores)

        referenced = self.database.existing_ids(referenced_ids(question)) if use_references else []
        return RetrievalResult(
            ranking=dedupe([*referenced, *ranking]),
            referenced=referenced,
            dense=dense,
            keyword=keyword,
            timings_ms=timings,
            mode=mode,
        )

    def retrieve(self, question: str, k: int, mode: RetrievalMode = "dense") -> RetrievalResult:
        result = self.rank(question, mode)
        top = result.ranking[:k]
        by_id = self.get_articles(top)
        result.articles = [by_id[i] for i in top if i in by_id]
        return result

    def get_articles(self, ids: list[str]) -> dict[str, Article]:
        """Articles by id (the ones that exist), for reading a reference directly."""
        return self.database.get_articles(ids)
