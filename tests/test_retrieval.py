import pytest

from rgpd_rag.db import Hit
from rgpd_rag.retrieval import best_per_article, dedupe, referenced_ids, rrf


def test_dedupe_keeps_first_position():
    assert dedupe(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_rrf_rewards_documents_found_by_both_searches():
    fused = rrf([["a", "b"], ["b", "c"]])
    assert fused == ["b", "a", "c"]  # b aparece en las dos listas; a y c solo en una


def test_best_per_article_uses_the_best_chunk():
    hits = [Hit(1, "A", ""), Hit(2, "B", ""), Hit(3, "A", "")]
    assert best_per_article(hits, [0.1, 0.5, 0.9]) == ["A", "B"]


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        ("¿Qué dice el artículo 9 del RGPD?", ["RGPD-art-9"]),
        ("artículo 7 de la LOPDGDD", ["LOPDGDD-art-7"]),
        ("Según la Ley Orgánica 3/2018, art. 22", ["LOPDGDD-art-22"]),
        ("¿Y los artículos 13 y 14 del RGPD?", ["RGPD-art-13", "RGPD-art-14"]),
        ("el artículo 6.1.f", ["RGPD-art-6", "LOPDGDD-art-6"]),
        ("considerando 47", ["RGPD-cons-47"]),
        ("¿Me pueden despedir por esto?", []),
    ],
)
def test_referenced_ids(question, expected):
    assert referenced_ids(question) == expected
