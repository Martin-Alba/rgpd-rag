"""Reordenación con un cross-encoder.

Los embeddings comparan pregunta y fragmento por separado: cada uno se resume en un vector
y luego se miden distancias. Un cross-encoder lee la pregunta y el fragmento juntos y puntúa
cuánto responde uno al otro. Es más preciso, pero también más lento (una pasada del modelo
por par), así que solo se aplica a los ~40 candidatos que traen los buscadores.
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

    def scores(self, question: str, texts: list[str]) -> list[float]:
        if not texts:
            return []
        return _model(self.model_name).predict([(question, t) for t in texts]).tolist()
