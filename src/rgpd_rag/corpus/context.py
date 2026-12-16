"""Plain-text context: each paragraph with a tag the model can cite."""

from __future__ import annotations

from rgpd_rag.corpus.ids import tag
from rgpd_rag.models import Article


def build_context(articles: list[Article]) -> str:
    parts = []
    for a in articles:
        header = f"## {a.title}" + (f" ({a.context})" if a.context else "")
        lines = [f"[{tag(a, i)}] {p}" for i, p in enumerate(a.paragraphs)]
        parts.append("\n".join([header, *lines]))
    return "\n\n".join(parts)
