"""Ids of the legal texts and tags of their paragraphs, in one place.

- **Id** of an article, recital or provision: `RGPD-art-6`, `RGPD-cons-47`, `LOPDGDD-da-17`,
  `LOPDGDD-art-53-bis`, `LOPDGDD-dd` (a provision with no number: "única").
- **Paragraph tag:** the id plus the paragraph number, counted from 1: `RGPD-art-6.1`. It's what
  local models cite and what the pre-check and the agent must point to.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from rgpd_rag.models import Article

ID = r"(?:RGPD|LOPDGDD)-[A-Za-z0-9-]+"  # an id inside a text
PARAGRAPH_TAG = rf"{ID}\.\d+"
_PARAGRAPH_TAG = re.compile(PARAGRAPH_TAG)


def tag(article: Article, index: int) -> str:
    """Tag of paragraph `index` (0-based) of an article: `RGPD-art-33.1`."""
    return f"{article.id}.{index + 1}"


def paragraph_index(articles: Iterable[Article]) -> dict[str, tuple[Article, int]]:
    """Every paragraph tag of these articles, with its article and paragraph index."""
    return {tag(a, i): (a, i) for a in articles for i in range(len(a.paragraphs))}


def find_tags(text: str) -> list[str]:
    """Paragraph tags in a text, in order and without repeats: "[RGPD-art-9.1], RGPD-art-9.2"."""
    return list(dict.fromkeys(_PARAGRAPH_TAG.findall(text)))


def article_id(paragraph_tag: str) -> str:
    """`RGPD-art-6.1` → `RGPD-art-6`."""
    return paragraph_tag.rsplit(".", 1)[0]


def is_recital(id_or_tag: str) -> bool:
    """Recitals (`RGPD-cons-…`) explain the law; they don't lay down the rule."""
    return "-cons-" in id_or_tag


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
