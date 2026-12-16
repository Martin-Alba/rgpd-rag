"""Reranking with a cross-encoder.

Embeddings compare question and chunk separately: each is reduced to a vector and then
distances are measured. A cross-encoder reads the question and the chunk together and scores
how well one answers the other. It is more accurate but also slower (one model pass per pair),
so it is only applied to the ~40 candidates the retrievers return.
"""

from __future__ import annotations

from functools import lru_cache

from sentence_transformers import CrossEncoder


@lru_cache(maxsize=2)
def _model(name: str) -> CrossEncoder:
    return CrossEncoder(name, max_length=512)


class Reranker:
    def __init__(self, model_name: str):
        self.model_name = model_name

    def load(self) -> None:
        """Loads the model now instead of on first use (a server does it at startup)."""
        _model(self.model_name)

    def scores(self, question: str, texts: list[str]) -> list[float]:
        if not texts:
            return []
        return _model(self.model_name).predict([(question, t) for t in texts]).tolist()
