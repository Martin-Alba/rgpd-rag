from pathlib import Path

from rgpd_rag.corpus.boe import clean, load_corpus, parse_lopdgdd, parse_rgpd, save_corpus

FIXTURES = Path(__file__).parent / "fixtures"


def _rgpd():
    return {a.id: a for a in parse_rgpd((FIXTURES / "rgpd_min.xml").read_text(encoding="utf-8"))}


def _lopd():
    xml = (FIXTURES / "lopdgdd_min.xml").read_text(encoding="utf-8")
    return {a.id: a for a in parse_lopdgdd(xml)}


def test_clean_removes_footnote_refs_and_special_spaces():
    assert clean("libertades (2).") == "libertades."
    assert clean("Artículo\xa09. Objeto") == "Artículo 9. Objeto"
    assert clean("letra a) del apartado 1") == "letra a) del apartado 1"


def test_rgpd_recitals_keep_following_paragraphs_and_skip_footnotes():
    arts = _rgpd()
    assert arts["RGPD-cons-1"].paragraphs == [
        "La protección de las personas físicas es un derecho fundamental."
    ]
    assert arts["RGPD-cons-2"].paragraphs == [
        "Los principios deben respetar las libertades.",
        "Segundo párrafo del considerando 2.",
    ]
    assert "RGPD-cons-3" not in arts


def test_rgpd_articles_have_heading_context_and_paragraphs():
    art = _rgpd()["RGPD-art-9"]
    assert art.kind == "articulo"
    assert art.heading.startswith("Artículo 9. Tratamiento")
    assert art.context == "CAPÍTULO II. Principios"
    assert len(art.paragraphs) == 2
    assert _rgpd()["RGPD-art-33"].context.endswith("· Sección 2")


def test_lopdgdd_uses_latest_consolidated_version():
    art = _lopd()["LOPDGDD-art-7"]
    assert "catorce años" in art.text
    assert "Versión antigua" not in art.text
    assert art.context == "TÍTULO I. Disposiciones generales"
    assert art.url.endswith("#a7")


def test_lopdgdd_bis_articles_and_dispositions_get_unique_ids():
    arts = _lopd()
    assert "LOPDGDD-art-53-bis" in arts
    disp = arts["LOPDGDD-da"]
    assert disp.kind == "disposicion"
    assert disp.number == "adicional primera"
    assert disp.context == "Disposiciones adicionales"
    assert disp.paragraphs == ["Texto de la disposición."]


def test_corpus_roundtrip(tmp_path):
    articles = list(_rgpd().values())
    path = tmp_path / "corpus.jsonl"
    save_corpus(articles, path)
    assert load_corpus(path) == articles
