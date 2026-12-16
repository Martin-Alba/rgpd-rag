"""The two tools over the corpus: search articles and read them.

They are used by the agent (`answering/agent.py`) and the MCP server (`mcp_server.py`), so they
return text meant for a model: `buscar` (search) only ids and titles (to keep the context small) and
`leer` (read) the full text with a tag per paragraph, which is what gets cited.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from rgpd_rag.config import RetrievalMode
from rgpd_rag.corpus.context import build_context
from rgpd_rag.corpus.ids import normalize_id
from rgpd_rag.models import Article
from rgpd_rag.search.retrieval import Retriever
from rgpd_rag.text import clean_text


class ArticleSource(Protocol):
    """What the agent and the MCP server need: search the corpus and read articles."""

    def search(self, query: str, k: int = 6) -> list[Article]: ...

    def read(self, refs: Iterable[str]) -> tuple[list[Article], list[str]]: ...


class Library:
    """Search and read over the database (an `ArticleSource`).

    `exclude` hides articles on purpose: the evaluation uses it to simulate the search not
    finding them and to check that the agent doesn't settle for others.
    """

    def __init__(
        self,
        retriever: Retriever,
        mode: RetrievalMode = "dense",
        exclude: Iterable[str] = (),
    ):
        self.retriever = retriever
        self.mode = mode
        self.exclude = set(exclude)

    def search(self, query: str, k: int = 6) -> list[Article]:
        # Queries come from a model or an MCP client: drop control characters (NUL breaks
        # PostgreSQL's full-text search).
        query = clean_text(query)
        articles = self.retriever.retrieve(query, k + len(self.exclude), self.mode).articles
        return [a for a in articles if a.id not in self.exclude][:k]

    def read(self, refs: Iterable[str]) -> tuple[list[Article], list[str]]:
        """Returns the articles found and the references that don't match any."""
        refs = [clean_text(ref) for ref in refs]
        pairs = list(dict.fromkeys((ref, normalize_id(ref)) for ref in refs))
        wanted = [i for _, i in pairs if i not in self.exclude]
        found = self.retriever.get_articles(list(dict.fromkeys(wanted)))
        articles = list({i: found[i] for _, i in pairs if i in found}.values())
        missing = [ref for ref, i in pairs if i not in found]
        return articles, missing


def format_search(articles: list[Article], already_read: Iterable[str] = ()) -> str:
    if not articles:
        return "Sin resultados."
    read = set(already_read)
    lines = []
    for a in articles:
        line = f"- {a.id}: {a.title}"
        line += f" ({a.context})" if a.context else ""
        line += " [ya leído]" if a.id in read else ""
        lines.append(line)
    return "\n".join(lines)


def format_read(articles: list[Article], missing: list[str], with_urls: bool = False) -> str:
    parts = []
    if articles:
        text = build_context(articles)
        if with_urls:
            text += "\n\n" + "\n".join(f"Texto oficial de {a.id}: {a.url}" for a in articles)
        parts.append(text)
    if missing:
        parts.append(
            f"No encontrados: {', '.join(missing)}. "
            "Usa ids como RGPD-art-6, RGPD-cons-46, LOPDGDD-art-7 o LOPDGDD-da-17."
        )
    return "\n\n".join(parts)
