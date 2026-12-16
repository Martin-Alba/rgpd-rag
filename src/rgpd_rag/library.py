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

# An id as the corpus writes it, in any case, optionally as a paragraph tag:
# RGPD-art-6, rgpd-cons-46, LOPDGDD-DA-17, LOPDGDD-art-53-bis, [RGPD-art-6.1], LOPDGDD-dd.
_ID = re.compile(
    r"(rgpd|lopdgdd)-(art|cons|da|df|dt|dd)(?:-(\d+))?(?:-(bis|ter|quater))?(?:\.\d+)?",
    re.IGNORECASE,
)
_PROVISIONS = {"adicional": "da", "transitoria": "dt", "final": "df", "derogatoria": "dd"}
_PROVISION = re.compile(
    r"disposici[oó]n\s+(adicional|transitoria|final|derogatoria)\s+(?:(\d+)|única\b)"
)
_RECITAL = re.compile(r"considerandos?\s+(\d+)")
_ARTICLE = re.compile(r"\b(?:art[íi]culos?|arts?\.?)\s*(\d+)(?:\s*(bis|ter|quater)\b)?")
_LAW_NUMBER = re.compile(r"\d+/\d+")  # "3/2018", "2016/679": the law's own number


def normalize_id(ref: str) -> str:
    """Turns "RGPD art. 6", "artículo 53 bis LOPDGDD" or "[RGPD-art-6.1]" into an id.

    When the reference is ambiguous it comes back unchanged, so it shows up as "not found"
    instead of pointing to a different article.
    """
    text = ref.strip().strip("[]`'\" ")
    if m := _ID.fullmatch(text):
        law, kind, number, suffix = m.groups()
        return "-".join(p for p in (law.upper(), kind.lower(), number, suffix) if p)
    low = text.lower()
    if "lopd" in low or "ley orgánica" in low:
        law = "LOPDGDD"
    elif any(w in low for w in ("rgpd", "gdpr", "reglamento")):
        law = "RGPD"
    else:
        return text
    if m := _PROVISION.search(low):
        kind = _PROVISIONS[m.group(1)]
        return f"{law}-{kind}-{m.group(2)}" if m.group(2) else f"{law}-{kind}"
    if m := _RECITAL.search(low):
        return f"{law}-cons-{m.group(1)}"
    if m := _ARTICLE.search(low):
        return f"{law}-art-{m.group(1)}" + (f"-{m.group(2)}" if m.group(2) else "")
    numbers = re.findall(r"\d+", _LAW_NUMBER.sub("", low))
    return f"{law}-art-{numbers[0]}" if len(numbers) == 1 else text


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
