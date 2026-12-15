"""Troceo de artículos en fragmentos para indexar.

El modelo de embeddings solo mira los primeros ~512 tokens de cada texto, y artículos como
el 4 del RGPD (definiciones) pasan de 9.000 caracteres. Por eso cada artículo se parte por
apartados en fragmentos de tamaño acotado, y cada fragmento lleva delante el nombre del
artículo: sin él, "3. El plazo será de un mes" no dice de qué habla.

La búsqueda trabaja con fragmentos, pero al modelo se le pasa siempre el artículo completo.
"""

from __future__ import annotations

from dataclasses import dataclass

from .sources import Article

MAX_CHARS = 1200


@dataclass(frozen=True)
class Chunk:
    article_id: str
    position: int  # orden del fragmento dentro del artículo
    text: str  # texto indexado, con el encabezado delante


def chunk_article(article: Article, max_chars: int = MAX_CHARS) -> list[Chunk]:
    header = f"{article.title}\n"
    groups: list[list[str]] = [[]]
    size = 0
    for paragraph in article.paragraphs:
        if groups[-1] and size + len(paragraph) > max_chars:
            groups.append([])
            size = 0
        groups[-1].append(paragraph)
        size += len(paragraph)
    return [
        Chunk(article.id, i, header + "\n".join(group)) for i, group in enumerate(groups) if group
    ]


def chunk_corpus(articles: list[Article], max_chars: int = MAX_CHARS) -> list[Chunk]:
    return [c for a in articles for c in chunk_article(a, max_chars)]
