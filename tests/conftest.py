"""Fakes shared by the tests: the API runs on them with no database, models or key."""

from dataclasses import dataclass, field

import pytest
from fastapi.testclient import TestClient

from rgpd_rag.api.app import create_app
from rgpd_rag.config import Settings, get_settings
from rgpd_rag.errors import DatabaseError
from rgpd_rag.models import Article
from rgpd_rag.search.library import Library
from rgpd_rag.search.retrieval import RetrievalResult


def article(id_: str, *paragraphs: str) -> Article:
    return Article(
        id_,
        id_.split("-")[0],
        "articulo",
        "",
        id_,
        "",
        f"https://www.boe.es/{id_}",
        list(paragraphs or ["1. Texto."]),
    )


class FakeDatabase:
    def __init__(self, model: str | None = "BAAI/bge-m3", down: bool = False):
        self.model, self.down = model, down

    def indexed_model(self) -> str | None:
        if self.down:
            raise DatabaseError("Error de conexión con la base de datos.")
        return self.model


class FakeRetriever:
    """Returns the given articles for any question, and records the questions."""

    def __init__(self, articles: list[Article]):
        self.articles = {a.id: a for a in articles}
        self.questions: list[str] = []

    def retrieve(self, question: str, k: int, mode: str = "dense") -> RetrievalResult:
        self.questions.append(question)
        ids = list(self.articles)[:k]
        return RetrievalResult(
            ranking=ids,
            articles=[self.articles[i] for i in ids],
            dense=ids,
            timings_ms={"embedding": 1.0, "dense": 2.0},
            mode=mode,  # type: ignore[arg-type]
        )

    def get_articles(self, ids: list[str]) -> dict[str, Article]:
        return {i: self.articles[i] for i in ids if i in self.articles}


@dataclass
class FakeServices:
    """Stands in for `services.Services`."""

    generator: object = None
    settings: Settings = field(default_factory=get_settings)
    database: FakeDatabase = field(default_factory=FakeDatabase)
    retriever: FakeRetriever = field(
        default_factory=lambda: FakeRetriever([article("RGPD-art-33", "1. En 72 horas.")])
    )

    def library(self, exclude=()) -> Library:
        return Library(self.retriever, self.settings.retrieval_mode, exclude)  # type: ignore[arg-type]

    def close(self) -> None:
        pass


@pytest.fixture
def services() -> FakeServices:
    return FakeServices()


@pytest.fixture
def client(services) -> TestClient:
    return TestClient(create_app(services=services), base_url="http://127.0.0.1")
