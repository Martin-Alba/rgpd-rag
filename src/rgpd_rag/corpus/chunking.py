"""Splitting articles into chunks for indexing.

The embedding model only looks at the first ~512 tokens of each text, and articles such as
GDPR article 4 (definitions) exceed 9,000 characters. So each article is split by paragraph
into chunks of bounded size, and each chunk starts with the article's name: without it,
"3. El plazo será de un mes" doesn't say what it is about.

Search works on chunks, but the model is always given the full article.
"""

from __future__ import annotations

from dataclasses import dataclass

from rgpd_rag.models import Article

MAX_CHARS = 1200


@dataclass(frozen=True)
class Chunk:
    article_id: str
    position: int  # order of the chunk within the article
    text: str  # indexed text, with the heading in front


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
