"""Embeddings con un modelo multilingüe local (sin clave ni coste por petición).

Por defecto, BAAI/bge-m3 (1024 dimensiones; ver EMBEDDING_MODEL en config.py). Si se usa un
modelo de la familia E5, se añaden los prefijos "query: " y "passage: " con los que se entrenó:
sin ellos rinde peor. bge-m3 no los necesita.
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

    @property
    def dimension(self) -> int:
        model = _model(self.model_name)
        getter = getattr(model, "get_embedding_dimension", None)  # sentence-transformers >= 5
        return getter() if getter else model.get_sentence_embedding_dimension()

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
