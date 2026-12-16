"""Embeddings with a local multilingual model (no API key, no per-request cost).

Default: BAAI/bge-m3 (1024 dimensions; see EMBEDDING_MODEL in config.py). With an E5-family
model, the "query: " and "passage: " prefixes it was trained with are added: it performs worse
without them. bge-m3 doesn't need them.
"""

from __future__ import annotations

from functools import lru_cache

from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=2)
def _model(name: str) -> SentenceTransformer:
    return SentenceTransformer(name)


class Embedder:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self._needs_prefix = "e5" in model_name.lower()

    def load(self) -> None:
        """Loads the model now instead of on first use (a server does it at startup)."""
        _model(self.model_name)

    @property
    def dimension(self) -> int:
        model = _model(self.model_name)
        getter = getattr(model, "get_embedding_dimension", None)  # sentence-transformers >= 5
        dimension = getter() if getter else model.get_sentence_embedding_dimension()
        if dimension is None:
            raise RuntimeError(f"{self.model_name} doesn't report its embedding dimension.")
        return int(dimension)

    def _encode(self, texts: list[str], prefix: str) -> list[list[float]]:
        if self._needs_prefix:
            texts = [prefix + t for t in texts]
        vectors = _model(self.model_name).encode(
            texts, normalize_embeddings=True, batch_size=32, show_progress_bar=len(texts) > 64
        )
        return vectors.tolist()

    def embed_passages(self, texts: list[str]) -> list[list[float]]:
        return self._encode(texts, "passage: ")

    def embed_query(self, text: str) -> list[float]:
        return self._encode([text], "query: ")[0]
