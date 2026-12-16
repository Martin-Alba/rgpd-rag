"""The full path of a question: search → check → (agent) → answer.

- If the check says the articles are enough, the answer is written from them.
- If they are not enough and the agent is on (`AGENT=fallback`, the default), the agent looks
  for the rule. If it finds it, the answer uses the articles it chose; if not, the user is warned.
- With `AGENT=always` the agent always researches (no prior check), to measure it.
- With `AGENT=off` it behaves as before: check and warning. An answer backed only by recitals
  is also turned into a warning, since there is no agent to hand it over to.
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
    initial: list[Article]  # what the search returned
    articles: list[Article]  # what the answer was written from (or attempted with)
    coverage: Coverage | None = None
    research: Research | None = None
    discarded: Answer | None = None  # answer discarded because it relied only on recitals
    timings_ms: dict[str, float] = field(default_factory=dict)


def only_recitals(answer: Answer) -> bool:
    """The answer cites something, but only recitals (they explain the rule, they don't set it)."""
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
            if not only_recitals(answer):
                response.answer = answer
                return response
            # The check said "enough", but the answer relies only on recitals: the rule
            # wasn't there. Discard it and hand over to the agent (or warn, with the agent off).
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
