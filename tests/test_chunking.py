from rgpd_rag.corpus.chunking import chunk_article
from rgpd_rag.models import Article


def _article(paragraphs):
    return Article(
        id="RGPD-art-4",
        law="RGPD",
        kind="articulo",
        number="4",
        heading="Artículo 4. Definiciones.",
        context="",
        url="",
        paragraphs=paragraphs,
    )


def test_every_chunk_starts_with_the_article_title():
    chunks = chunk_article(_article(["a" * 500, "b" * 500, "c" * 500]), max_chars=1000)
    assert len(chunks) == 2
    assert all(c.text.startswith("RGPD · Artículo 4. Definiciones.\n") for c in chunks)
    assert [c.position for c in chunks] == [0, 1]


def test_paragraphs_are_never_split():
    chunks = chunk_article(_article(["x" * 3000, "y"]), max_chars=1000)
    assert ["x" * 3000 in chunks[0].text, chunks[1].text.endswith("y")] == [True, True]


def test_short_article_is_one_chunk():
    assert len(chunk_article(_article(["uno", "dos"]))) == 1
