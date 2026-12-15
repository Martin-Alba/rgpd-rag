"""Contexto en texto plano: cada apartado con una etiqueta que el modelo puede citar."""

from __future__ import annotations

from .sources import Article


def tag(article: Article, index: int) -> str:
    """Etiqueta del apartado `index` (0-based) de un artículo: `RGPD-art-33.1`."""
    return f"{article.id}.{index + 1}"


def build_context(articles: list[Article]) -> str:
    parts = []
    for a in articles:
        header = f"## {a.title}" + (f" ({a.context})" if a.context else "")
        lines = [f"[{tag(a, i)}] {p}" for i, p in enumerate(a.paragraphs)]
        parts.append("\n".join([header, *lines]))
    return "\n\n".join(parts)
