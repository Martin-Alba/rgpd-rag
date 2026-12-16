"""The two tools over the corpus: search articles and read them.

They are used by the agent (`agent.py`) and the MCP server (`mcp_server.py`), so they return
text meant for a model: `buscar` (search) only ids and titles (to keep the context small) and
`leer` (read) the full text with a tag per paragraph, which is what gets cited.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from . import db
from .context import build_context
from .retrieval import Retriever
from .security import clean_text
from .sources import Article

_ID = re.compile(r"(RGPD|LOPDGDD)-(art|cons|da|df|dt|dd)(-[0-9a-z-]+)?")
_TAG_SUFFIX = re.compile(r"\.\d+$")  # RGPD-art-6.1 → RGPD-art-6


def normalize_id(ref: str) -> str:
    """Turns "RGPD art. 6", "artículo 53 bis LOPDGDD" or "[RGPD-art-6.1]" into an id."""
    text = ref.strip().strip("[]`'\" ")
    if _ID.fullmatch(_TAG_SUFFIX.sub("", text)):
        return _TAG_SUFFIX.sub("", text)
    low = text.lower()
    if "lopd" in low or "ley orgánica" in low:
        law = "LOPDGDD"
    elif any(w in low for w in ("rgpd", "gdpr", "reglamento")):
        law = "RGPD"
    else:
        return text
    number = re.search(r"(\d+)(?:\s*(bis|ter|quater))?", low)
    if not number:
        return text
    kind = "cons" if "consider" in low else "art"
    suffix = f"-{number.group(2)}" if number.group(2) else ""
    return f"{law}-{kind}-{number.group(1)}{suffix}"


class Library:
    """Search and read over the database.

    `exclude` hides articles on purpose: the evaluation uses it to simulate the search not
    finding them and to check that the agent doesn't settle for others.
    """

    def __init__(self, retriever: Retriever, mode: str = "dense", exclude: Iterable[str] = ()):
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
        found = db.get_articles(self.retriever.conn, list(dict.fromkeys(wanted)))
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
