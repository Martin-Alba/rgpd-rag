"""Comprobación previa: ¿bastan los artículos recuperados para responder?

Cuando la búsqueda no trae el artículo que responde, el modelo tiende a contestar igualmente
con lo que tiene (considerandos genéricos, un artículo de un caso parecido…). Cada frase queda
bien citada, pero la respuesta en conjunto engaña. Ver el README, «Lo que la tabla no ve».

Antes de responder se hace una llamada corta con los mismos artículos y la pregunta. El modelo
tiene que señalar qué apartado contiene la regla que responde (sin esa línea, no basta), y el
código lo comprueba: la
etiqueta debe existir en el contexto y no puede ser un considerando (los considerandos explican
la finalidad de la norma, no son la regla). Un «sí» a secas no basta: en las pruebas, el modelo
contestaba «sí» con seis considerandos genéricos. Si no hay regla, no se genera respuesta y se
dice qué falta.

Si el veredicto no se puede leer, se responde igualmente (falla abierto): un error de formato
no debe bloquear una respuesta.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .generation import Answer, Segment

CHECK_INSTRUCTION = """\
No respondas todavía. Primero decide si los apartados anteriores permiten responder a la \
pregunta.

- «sí» si contienen la regla que responde a la pregunta, aunque no cubran todos los matices.
- «no» si solo tratan el tema de forma general o indirecta (por ejemplo, considerandos que \
explican la finalidad pero no la regla), o si tratan un caso distinto del que se pregunta.

Contesta solo con estas tres líneas:
REGLA: la etiqueta del apartado que contiene esa regla, por ejemplo [RGPD-art-6.1], o «ninguna»
SUFICIENTE: sí o no
FALTA: qué información necesaria no está en los apartados, en una frase (o «nada»)"""

_VERDICT = re.compile(r"SUFICIENTE\s*:\s*\**\s*(s[ií]|no)\b", re.IGNORECASE)
_MISSING = re.compile(r"FALTA\s*:\s*\**\s*(.+)", re.IGNORECASE)
_RULE = re.compile(r"REGLA\s*:\s*(.*)", re.IGNORECASE)
_TAG = re.compile(r"(?:RGPD|LOPDGDD)-[A-Za-z0-9-]+\.\d+")


@dataclass
class Coverage:
    sufficient: bool
    missing: str = ""
    parsed: bool = True
    raw: str = ""
    rule: list[str] = field(default_factory=list)


def is_normative(label: str) -> bool:
    """Los considerandos (`RGPD-cons-…`) explican la norma; no son la regla."""
    return "-cons-" not in label


def parse_coverage(text: str, valid_tags: set[str] | None = None) -> Coverage:
    """Lee el veredicto. Con `valid_tags`, además exige una regla normativa del contexto."""
    verdict = _VERDICT.search(text)
    if not verdict:
        return Coverage(sufficient=True, parsed=False, raw=text)
    missing = _MISSING.search(text)
    reason = missing.group(1).strip().strip("*").strip() if missing else ""
    if reason.lower().rstrip(".") in ("nada", "ninguna", "-"):
        reason = ""
    rule_line = _RULE.search(text)
    rule = _TAG.findall(rule_line.group(1)) if rule_line else []
    sufficient = verdict.group(1).lower() != "no"
    # Sin línea REGLA no hay nada que verificar: no se acepta el «sí» a ciegas.
    if sufficient and valid_tags is not None:
        grounded = [t for t in rule if t in valid_tags and is_normative(t)]
        if not grounded:
            sufficient = False
            reason = reason or (
                "ninguno de los apartados encontrados fija la regla que responde a la pregunta"
            )
    return Coverage(sufficient, reason, True, text, rule)


def insufficient_answer(model: str, coverage: Coverage) -> Answer:
    text = "Los artículos encontrados no bastan para responder con seguridad a esta pregunta."
    if coverage.missing:
        text += f" Falta: {coverage.missing[0].lower()}{coverage.missing[1:]}"
        text += "" if text.endswith(".") else "."
    text += " Revisa los artículos recuperados o reformula la pregunta."
    return Answer([Segment(text)], model, insufficient=True, missing=coverage.missing)
