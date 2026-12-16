import pytest

from rgpd_rag.search.db import Hit
from rgpd_rag.search.retrieval import best_per_article, dedupe, referenced_ids, rrf


def test_dedupe_keeps_first_position():
    assert dedupe(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_rrf_rewards_documents_found_by_both_searches():
    fused = rrf([["a", "b"], ["b", "c"]])
    assert fused == ["b", "a", "c"]  # b is in both lists; a and c in only one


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
        ("artículos 6, 7 y 9 del RGPD", ["RGPD-art-6", "RGPD-art-7", "RGPD-art-9"]),
        ("art.9 RGPD", ["RGPD-art-9"]),
        ("artículo 53 bis de la LOPDGDD", ["LOPDGDD-art-53-bis"]),
        ("el artículo 17 y el Reglamento 2016/679", ["RGPD-art-17"]),  # 2016 isn't an article
        ("¿Qué parte 6 del RGPD?", []),
    ],
)
def test_referenced_ids(question, expected):
    assert referenced_ids(question) == expected
