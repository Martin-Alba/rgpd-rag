"""Pre-answer check: are the retrieved articles enough to answer?

When the search doesn't bring the article that answers, the model tends to answer anyway with
what it has (generic recitals, an article about a similar case…). Each sentence is properly
cited, but the answer as a whole is misleading. See the README, "Evaluation > Answers".

Before answering, a short call is made with the same articles and the question. The model has
to name the paragraph that contains the rule that answers it (without that line, it's not
enough), and the code checks it: the tag must exist in the context and can't be a recital
(recitals explain the purpose of the law, they aren't the rule). A bare "yes" isn't enough: in
testing, the model answered "yes" with six generic recitals. If there is no rule, no answer is
generated and the user is told what is missing.

If the verdict can't be read, the answer is generated anyway (fails open): a formatting error
shouldn't block an answer.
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

# Local models often bold the labels ("**SUFICIENTE**: no", "**SUFICIENTE:** no").
_VERDICT = re.compile(r"SUFICIENTE\**\s*:\s*\**\s*(s[ií]|no)\b", re.IGNORECASE)
_MISSING = re.compile(r"FALTA\**\s*:\s*\**\s*(.+)", re.IGNORECASE)
_RULE = re.compile(r"REGLA\**\s*:\s*(.*)", re.IGNORECASE)
_TAG = re.compile(r"(?:RGPD|LOPDGDD)-[A-Za-z0-9-]+\.\d+")


@dataclass
class Coverage:
    sufficient: bool
    missing: str = ""
    parsed: bool = True
    raw: str = ""
    rule: list[str] = field(default_factory=list)


def is_normative(label: str) -> bool:
    """Recitals (`RGPD-cons-…`) explain the law; they aren't the rule."""
    return "-cons-" not in label


def parse_coverage(text: str, valid_tags: set[str] | None = None) -> Coverage:
    """Reads the verdict. With `valid_tags`, it also requires a normative rule from the context."""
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
    # Without a REGLA line there is nothing to verify: a blind "yes" is not accepted.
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
