"""Plain-text context: each paragraph with a tag the model can cite."""

from __future__ import annotations

from .sources import Article


def tag(article: Article, index: int) -> str:
    """Tag of paragraph `index` (0-based) of an article: `RGPD-art-33.1`."""
    return f"{article.id}.{index + 1}"


def build_context(articles: list[Article]) -> str:
    parts = []
    for a in articles:
        header = f"## {a.title}" + (f" ({a.context})" if a.context else "")
        lines = [f"[{tag(a, i)}] {p}" for i, p in enumerate(a.paragraphs)]
        parts.append("\n".join([header, *lines]))
    return "\n\n".join(parts)
