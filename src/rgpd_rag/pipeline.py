"""El recorrido completo de una pregunta: búsqueda → comprobación → (agente) → respuesta.

- Si la comprobación dice que los artículos bastan, se responde con ellos.
- Si no bastan y el agente está activado (`AGENT=fallback`, por defecto), el agente busca la
  regla. Si la encuentra, se responde con los artículos que eligió; si no, se avisa.
- Con `AGENT=always` el agente investiga siempre (sin comprobación previa), para medirlo.
- Con `AGENT=off` se comporta como antes: comprobación y aviso.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Literal

from .agent import Research, Researcher
from .context import tag
from .coverage import Coverage, insufficient_answer, is_normative, parse_coverage
from .generation import Answer, GenerationError
from .library import Library
from .sources import Article

AgentMode = Literal["off", "fallback", "always"]
AGENT_MODES = ("off", "fallback", "always")


@dataclass
class Response:
    answer: Answer
    initial: list[Article]  # lo que trajo la búsqueda
    articles: list[Article]  # con lo que se respondió (o se intentó)
    coverage: Coverage | None = None
    research: Research | None = None
    discarded: Answer | None = None  # respuesta descartada por apoyarse solo en considerandos
    timings_ms: dict[str, float] = field(default_factory=dict)


def only_recitals(answer: Answer) -> bool:
    """La respuesta cita algo, pero solo considerandos (que explican la norma, no la fijan)."""
    cited = answer.cited_ids
    return bool(cited) and not any(is_normative(f"{i}.1") for i in cited)


def respond(
    question: str,
    library: Library,
    generator,
    k: int = 6,
    check: bool = True,
    agent: AgentMode = "fallback",
    max_steps: int = 6,
) -> Response:
    if agent not in AGENT_MODES:
        raise GenerationError(
            f"AGENT={agent!r} no es válido. Opciones: {', '.join(AGENT_MODES)}.", 503
        )
    timings: dict[str, float] = {}

    def timed(name, fn, *args):
        t = time.perf_counter()
        try:
            return fn(*args)
        finally:
            timings[name] = round((time.perf_counter() - t) * 1000, 1)

    initial = timed("search", library.search, question, k)
    response = Response(Answer([], generator.model), initial, initial, timings_ms=timings)

    hint = ""
    if agent != "always":
        if not check:
            response.answer = timed("generation", generator.answer, question, initial)
            return response
        valid = {tag(a, i) for a in initial for i in range(len(a.paragraphs))}
        coverage = timed("check", lambda: parse_coverage(generator.check(question, initial), valid))
        response.coverage = coverage
        if coverage.sufficient:
            answer = timed("generation", generator.answer, question, initial)
            if agent == "off" or not only_recitals(answer):
                response.answer = answer
                return response
            # La comprobación dijo «basta», pero la respuesta solo se apoya en considerandos:
            # la regla no estaba. Se descarta y se pasa al agente.
            response.discarded = answer
            timings["discarded_generation"] = timings.pop("generation")
            coverage = Coverage(False, "la respuesta solo se apoyaba en considerandos")
            response.coverage = coverage
        if agent == "off":
            response.answer = insufficient_answer(generator.model, coverage)
            return response
        hint = coverage.missing

    researcher = Researcher(library, generator, max_steps)
    research = timed("agent", researcher.research, question, initial, hint)
    response.research = research
    if research.sufficient:
        response.articles = research.articles
        response.answer = timed("generation", generator.answer, question, research.articles)
    else:
        response.answer = insufficient_answer(
            generator.model, Coverage(False, research.missing or hint)
        )
    return response
