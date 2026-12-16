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
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, TypeVar

from rgpd_rag.answering.agent import Research, Researcher, Step
from rgpd_rag.answering.coverage import Coverage, insufficient_answer, parse_coverage
from rgpd_rag.config import AGENT_MODES, AgentMode
from rgpd_rag.corpus.ids import is_recital, paragraph_index
from rgpd_rag.errors import ConfigError
from rgpd_rag.models import LLM, Answer, Article
from rgpd_rag.search.library import ArticleSource

T = TypeVar("T")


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
    return bool(cited) and all(is_recital(i) for i in cited)


# Progress events, for the streaming endpoint (api/app.py) and the web UI. Each one is a small dict:
#   {"event": "stage", "stage": "search" | "check" | "agent" | "answer", "state": "running"}
#   {"event": "stage", "stage": ..., "state": "done" | "discarded", "ms": 512.3, ...details}
#       search: {"found": 6}   check: {"sufficient": True}   agent: {"rule": "RGPD-art-6.1"}
#   {"event": "agent_step", "tool": "buscar", "args": {...}, "result": "RGPD-art-6, …"}
# "answer" can run twice: if the first answer is discarded (it cited only recitals), the agent
# runs and then the answer is written again.
OnEvent = Callable[[dict[str, Any]], None]


def respond(
    question: str,
    library: ArticleSource,
    generator: LLM,
    *,
    k: int = 6,
    check: bool = True,
    agent: AgentMode = "fallback",
    max_steps: int = 6,
    on_event: OnEvent | None = None,
) -> Response:
    if agent not in AGENT_MODES:
        raise ConfigError(f"AGENT={agent!r} no es válido. Opciones: {', '.join(AGENT_MODES)}.")
    timings: dict[str, float] = {}
    emit: OnEvent = on_event or (lambda event: None)

    def stage(name: str, timing: str, fn: Callable[..., T], *args: Any) -> tuple[T, float]:
        emit({"event": "stage", "stage": name, "state": "running"})
        t = time.perf_counter()
        try:
            result = fn(*args)
        finally:
            timings[timing] = elapsed = round((time.perf_counter() - t) * 1000, 1)
        return result, elapsed

    def done(name: str, ms: float, state: str = "done", **details: Any) -> None:
        emit({"event": "stage", "stage": name, "state": state, "ms": ms, **details})

    def write(articles: list[Article]) -> Answer:
        answer, ms = stage("answer", "generation", generator.answer, question, articles)
        done("answer", ms)
        return answer

    initial, ms = stage("search", "search", library.search, question, k)
    done("search", ms, found=len(initial))
    response = Response(Answer([], generator.model), initial, initial, timings_ms=timings)

    hint = ""
    if agent != "always":
        if not check:
            response.answer = write(initial)
            return response
        valid = set(paragraph_index(initial))
        coverage, ms = stage(
            "check", "check", lambda: parse_coverage(generator.check(question, initial), valid)
        )
        done("check", ms, sufficient=coverage.sufficient)
        response.coverage = coverage
        if coverage.sufficient:
            answer, ms = stage("answer", "generation", generator.answer, question, initial)
            if not only_recitals(answer):
                done("answer", ms)
                response.answer = answer
                return response
            # The check said "enough", but the answer relies only on recitals: the rule
            # wasn't there. Discard it and hand over to the agent (or warn, with the agent off).
            done("answer", ms, state="discarded")
            response.discarded = answer
            timings["discarded_generation"] = timings.pop("generation")
            coverage = Coverage(False, "la respuesta solo se apoyaba en considerandos")
            response.coverage = coverage
        if agent == "off":
            response.answer = insufficient_answer(generator.model, coverage)
            return response
        hint = coverage.missing

    def on_step(step: Step) -> None:
        emit({"event": "agent_step", "tool": step.tool, "args": step.args, "result": step.result})

    researcher = Researcher(library, generator, max_steps)
    research, ms = stage("agent", "agent", researcher.research, question, initial, hint, on_step)
    done("agent", ms, rule=research.rule)
    response.research = research
    if research.sufficient:
        response.articles = research.articles
        response.answer = write(research.articles)
    else:
        response.answer = insufficient_answer(
            generator.model, Coverage(False, research.missing or hint)
        )
    return response
