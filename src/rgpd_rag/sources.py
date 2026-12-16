"""Download and parsing of the official texts published by the BOE.

- RGPD (GDPR): Regulation (EU) 2016/679, in the OJEU version published by the BOE
  (DOUE-L-2016-80807).
- LOPDGDD: Organic Law 3/2018, consolidated text (BOE-A-2018-16673), via the open data API.

Each document becomes a list of `Article`: articles, recitals and provisions, with their
paragraphs split. Paragraphs are the smallest unit the model can cite.
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from collections.abc import Iterable, Iterator
from dataclasses import asdict, dataclass, field
from pathlib import Path

import httpx

RGPD_ID = "DOUE-L-2016-80807"
LOPDGDD_ID = "BOE-A-2018-16673"
RGPD_XML_URL = f"https://www.boe.es/buscar/xml.php?id={RGPD_ID}"
LOPDGDD_XML_URL = (
    f"https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/{LOPDGDD_ID}/texto"
)
RGPD_URL = f"https://www.boe.es/buscar/doc.php?id={RGPD_ID}"
LOPDGDD_URL = f"https://www.boe.es/buscar/act.php?id={LOPDGDD_ID}"

# Paragraph classes that aren't legal text (footnotes, signatures, etc.).
_SKIP_CLASSES = {"cita_con_pleca", "nota_pie", "nota_pie_2", "firma_rey", "firma_ministro"}
_FOOTNOTE_REF = re.compile(r"\s\(\d{1,2}\)(?=[\s,.;:)]|$)")
_ARTICLE_HEADING = re.compile(r"^Artículo\s+(\d+)\s*(?:\.\s*(.*))?$")
_RECITAL_START = re.compile(r"^(\d{1,3})\.\s+(.*)$")


@dataclass
class Article:
    """A citable unit: article, recital or provision."""

    id: str  # stable, e.g. "RGPD-art-9", "RGPD-cons-47", "LOPDGDD-da-2"
    law: str  # "RGPD" | "LOPDGDD"
    kind: str  # "articulo" | "considerando" | "disposicion"
    number: str  # "9", "47", "adicional primera"...
    heading: str  # "Artículo 9. Tratamiento de categorías especiales de datos personales."
    context: str  # chapter / title it belongs to
    url: str
    paragraphs: list[str] = field(default_factory=list)

    @property
    def title(self) -> str:
        return f"{self.law} · {self.heading}"

    @property
    def text(self) -> str:
        return "\n".join(self.paragraphs)


def clean(text: str) -> str:
    text = text.replace("\xa0", " ").replace(" ", " ")
    text = _FOOTNOTE_REF.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def _paragraphs(elements: Iterable[ET.Element]) -> Iterator[tuple[str, str]]:
    """(class, cleaned text) of each non-empty <p>."""
    for el in elements:
        if el.tag != "p":
            continue
        text = clean("".join(el.itertext()))
        if text:
            yield el.get("class", ""), text


# --------------------------------------------------------------------------- RGPD


def parse_rgpd(xml: str) -> list[Article]:
    root = ET.fromstring(xml)
    body = root.find("texto")
    if body is None:
        raise ValueError("GDPR XML has no <texto> element")

    articles: list[Article] = []
    current: Article | None = None
    in_articles = False
    chapter_num = chapter_title = section = ""
    pending: str | None = None  # 'chapter' while waiting for the chapter title

    for cls, text in _paragraphs(body):
        if cls in _SKIP_CLASSES:
            continue
        if not in_articles:
            if text.startswith("Han adoptado el presente Reglamento"):
                in_articles = True
                current = None
                continue
            m = _RECITAL_START.match(text)
            if m:
                current = Article(
                    id=f"RGPD-cons-{m.group(1)}",
                    law="RGPD",
                    kind="considerando",
                    number=m.group(1),
                    heading=f"Considerando {m.group(1)}",
                    context="Considerandos",
                    url=RGPD_URL,
                    paragraphs=[m.group(2)],
                )
                articles.append(current)
            elif current is not None:
                current.paragraphs.append(text)
            continue

        if cls == "capitulo_num":
            chapter_num, chapter_title, section, pending = text, "", "", "chapter"
            current = None
            continue
        if cls == "capitulo_tit" or pending == "chapter":
            chapter_title, pending = text, None
            continue
        if cls == "seccion":
            section = text
            current = None
            continue
        if cls == "articulo":
            m = _ARTICLE_HEADING.match(text)
            if not m:
                raise ValueError(f"Unexpected article heading: {text!r}")
            context = " · ".join(p for p in (f"{chapter_num}. {chapter_title}", section) if p)
            current = Article(
                id=f"RGPD-art-{m.group(1)}",
                law="RGPD",
                kind="articulo",
                number=m.group(1),
                heading=text,
                context=context,
                url=RGPD_URL,
            )
            articles.append(current)
            continue
        if current is not None:
            current.paragraphs.append(text)

    return [a for a in articles if a.paragraphs]


# ------------------------------------------------------------------------ LOPDGDD


_DISPOSITION_GROUPS = {
    "adicional": "Disposiciones adicionales",
    "transitoria": "Disposiciones transitorias",
    "derogatoria": "Disposición derogatoria",
    "final": "Disposiciones finales",
}


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_lopdgdd(xml: str) -> list[Article]:
    root = ET.fromstring(xml)
    text_root = root.find("./data/texto")
    if text_root is None:
        raise ValueError("LOPDGDD XML has no data/texto element")

    articles: list[Article] = []
    headings: dict[str, str] = {}  # "TÍTULO" / "CAPÍTULO" -> current text

    for block in text_root.findall("bloque"):
        versions = block.findall("version")
        if not versions:
            continue
        latest = versions[-1]  # consolidated text: the last version is the one in force
        paras = [(c, t) for c, t in _paragraphs(latest) if c not in _SKIP_CLASSES]
        block_type, title, bid = block.get("tipo"), block.get("titulo", ""), block.get("id", "")

        if block_type == "encabezado":
            label = ". ".join(t.rstrip(".") for _, t in paras) or title
            level = "TÍTULO" if title.upper().startswith("TÍTULO") else "CAPÍTULO"
            headings[level] = label
            if level == "TÍTULO":
                headings.pop("CAPÍTULO", None)
            continue
        if block_type != "precepto" or not paras:
            continue

        heading = paras[0][1] if paras[0][0] in {"articulo", "articulo_2"} else title
        body = [t for c, t in paras[1:]] if heading != title else [t for _, t in paras]
        m = re.match(r"^Artículo\s+(\d+(?:\s+(?:bis|ter|quater))?)", title)
        if m:
            number = m.group(1)
            aid, kind = f"LOPDGDD-art-{_slug(number)}", "articulo"
        else:
            aid, kind = f"LOPDGDD-{_slug(bid)}", "disposicion"
            number = title.removeprefix("Disposición ").strip()
        if kind == "disposicion":
            group = number.split()[0] if number else ""
            context = _DISPOSITION_GROUPS.get(group, "Disposiciones")
        else:
            context = " · ".join(headings[k] for k in ("TÍTULO", "CAPÍTULO") if k in headings)
        articles.append(
            Article(
                id=aid,
                law="LOPDGDD",
                kind=kind,
                number=number,
                heading=heading,
                context=context,
                url=f"{LOPDGDD_URL}#{bid}",
                paragraphs=body,
            )
        )
    return [a for a in articles if a.paragraphs]


# -------------------------------------------------------------------- I/O and CLI


def download(client: httpx.Client | None = None) -> tuple[str, str]:
    own = client is None
    client = client or httpx.Client(timeout=60, follow_redirects=True)
    try:
        rgpd = client.get(RGPD_XML_URL)
        rgpd.raise_for_status()
        lopd = client.get(LOPDGDD_XML_URL, headers={"Accept": "application/xml"})
        lopd.raise_for_status()
        return rgpd.text, lopd.text
    finally:
        if own:
            client.close()


def build_corpus() -> list[Article]:
    rgpd_xml, lopd_xml = download()
    return parse_rgpd(rgpd_xml) + parse_lopdgdd(lopd_xml)


def save_corpus(articles: list[Article], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for a in articles:
            f.write(json.dumps(asdict(a), ensure_ascii=False) + "\n")


def load_corpus(path: Path) -> list[Article]:
    with path.open(encoding="utf-8") as f:
        return [Article(**json.loads(line)) for line in f if line.strip()]
