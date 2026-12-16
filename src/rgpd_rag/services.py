"""Builds what every entry point needs (API, CLI, MCP server) from the settings, in one place.

Before this, each entry point assembled the retriever on its own and they had drifted apart
(only the CLI checked the index, the MCP server ignored the reranker).
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field

from .config import Settings
from .db import Database
from .embeddings import Embedder
from .errors import DatabaseError
from .library import Library
from .models import LLM
from .providers import make_generator
from .reranking import Reranker
from .retrieval import Retriever


@dataclass
class Services:
    settings: Settings
    database: Database
    retriever: Retriever
    _generator: LLM | None = field(default=None, repr=False)

    def library(self, exclude: Iterable[str] = ()) -> Library:
        return Library(self.retriever, self.settings.retrieval_mode, exclude)

    @property
    def generator(self) -> LLM:
        """Built on first use: search and retrieval evaluation don't need a model or a key."""
        if self._generator is None:
            self._generator = make_generator(self.settings)
        return self._generator

    def close(self) -> None:
        self.database.close()


def check_index(database: Database, embedding_model: str) -> None:
    """The database must be indexed, and with the embedding model the settings use."""
    model = database.indexed_model()
    if model is None:
        raise DatabaseError("La base de datos está vacía. Ejecuta antes: rgpd-rag index")
    if model != embedding_model:
        raise DatabaseError(
            f"El índice se creó con {model}, pero la configuración usa {embedding_model}. "
            "Vuelve a ejecutar: rgpd-rag index"
        )


def open_services(settings: Settings, preload: bool = False) -> Services:
    """Opens the database pool, checks the index and prepares the retriever.

    With `preload`, the models are loaded now (a server does this at startup, so the first
    request isn't slow and two concurrent first requests don't load them twice).
    """
    database = Database.open(settings.database_url)
    try:
        check_index(database, settings.embedding_model)
        embedder = Embedder(settings.embedding_model)
        reranker = Reranker(settings.reranker_model) if settings.reranker_model else None
        if preload:
            embedder.load()
            if reranker:
                reranker.load()
    except Exception:
        database.close()
        raise
    return Services(settings, database, Retriever(database, embedder, reranker))
