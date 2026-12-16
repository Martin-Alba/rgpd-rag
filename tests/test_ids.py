import pytest

from rgpd_rag.corpus.ids import (
    article_id,
    find_tags,
    is_recital,
    normalize_id,
    paragraph_index,
    tag,
)
from rgpd_rag.models import Article


def test_tags_count_paragraphs_from_one():
    a = Article("RGPD-art-6", "RGPD", "articulo", "6", "Artículo 6.", "", "", ["1. a", "2. b"])
    assert tag(a, 0) == "RGPD-art-6.1"
    assert paragraph_index([a]) == {"RGPD-art-6.1": (a, 0), "RGPD-art-6.2": (a, 1)}
    assert article_id("RGPD-art-6.2") == "RGPD-art-6"
    assert article_id("LOPDGDD-art-53-bis.1") == "LOPDGDD-art-53-bis"


def test_recitals_are_not_rules():
    assert is_recital("RGPD-cons-40") and is_recital("RGPD-cons-40.1")
    assert not is_recital("RGPD-art-6.1") and not is_recital("LOPDGDD-da-17")


@pytest.mark.parametrize(
    ("ref", "expected"),
    [
        ("RGPD-art-6", "RGPD-art-6"),
        ("[RGPD-art-6.1]", "RGPD-art-6"),
        ("RGPD art. 6", "RGPD-art-6"),
        ("artículo 53 bis LOPDGDD", "LOPDGDD-art-53-bis"),
        ("considerando 40 del Reglamento", "RGPD-cons-40"),
        ("LOPDGDD-da-17", "LOPDGDD-da-17"),
        ("algo raro", "algo raro"),
        # Any case, and other kinds of provisions: never a different article.
        ("rgpd-cons-46", "RGPD-cons-46"),
        ("LOPDGDD-DA-17", "LOPDGDD-da-17"),
        ("[LOPDGDD-art-53-bis.2]", "LOPDGDD-art-53-bis"),
        ("disposición adicional 17 LOPDGDD", "LOPDGDD-da-17"),
        ("disposición derogatoria única de la LOPDGDD", "LOPDGDD-dd"),
        ("art.9 RGPD", "RGPD-art-9"),
        # The law's own number ("3/2018", "2016/679") is not the article.
        ("Ley Orgánica 3/2018, artículo 7", "LOPDGDD-art-7"),
        ("Reglamento (UE) 2016/679, artículo 6", "RGPD-art-6"),
        # Ambiguous: left unchanged, so it shows up as "not found".
        ("Ley Orgánica 3/2018", "Ley Orgánica 3/2018"),
        (
            "disposición adicional decimoséptima LOPDGDD",
            "disposición adicional decimoséptima LOPDGDD",
        ),
    ],
)
def test_normalize_id(ref, expected):
    assert normalize_id(ref) == expected


def test_find_tags_accepts_several():
    assert find_tags("[RGPD-art-9.1], RGPD-art-9.2 y LOPDGDD-da-17.1") == [
        "RGPD-art-9.1",
        "RGPD-art-9.2",
        "LOPDGDD-da-17.1",
    ]
