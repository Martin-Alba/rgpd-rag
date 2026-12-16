"""Answer evaluation: how each model uses the context it gets.

Uses the same questions as the retrieval evaluation. For each one it retrieves the articles,
generates the answer with the configured model and measures:

- **With citations:** % of answers with at least one valid citation.
- **Invented citations:** citations that don't match any paragraph that was sent. With Claude
  it's 0 by construction; with models without native citations they are detected and dropped.
- **Cites the expected article:** of the questions where an expected article reached the
  context, % of answers that cite it. Separates model failures from retrieval failures.
- **Latency** of generation (median and maximum).
- **Context check** (`CONTEXT_CHECK`, see answering/coverage.py): how many answers are flagged as
  "the articles aren't enough". When the expected article is in the context, it's a false
  alarm; when it isn't, it's a correct call.

With `--without-expected` the expected articles are removed from the context on purpose (it is
filled with the next search results). That gives one negative case per question to measure
whether the check detects that the context isn't enough, not just the few real retrieval misses.

It doesn't measure whether each sentence says the same as the cited paragraph: that would need
a manual review or a judge model. That's why the report includes the full answers.
"""

from __future__ import annotations

import re
import statistics
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field

from rgpd_rag.answering.agent import Research
from rgpd_rag.answering.pipeline import Response, respond
from rgpd_rag.config import AgentMode
from rgpd_rag.errors import GenerationError
from rgpd_rag.evaluation.retrieval import Question
from rgpd_rag.models import LLM, Answer
from rgpd_rag.search.library import ArticleSource


@dataclass
class AnswerResult:
    question: Question
    context_ids: list[str]  # articles the answer was based on (or attempted with)
    initial_ids: list[str] = field(default_factory=list)  # the ones the search returned
    response: Response | None = None
    answer: Answer | None = None
    seconds: float = 0.0
    error: str = ""
    cited: list[str] = field(default_factory=list)

    @property
    def expected_in_context(self) -> bool:
        return any(e in self.context_ids for e in self.question.expected)

    @property
    def cites_expected(self) -> bool:
        return any(e in self.cited for e in self.question.expected)

    @property
    def expected_in_initial(self) -> bool:
        return any(e in self.initial_ids for e in self.question.expected)

    @property
    def research(self) -> Research | None:
        return self.response.research if self.response else None

    @property
    def agent_used(self) -> bool:
        return self.research is not None

    @property
    def timings_ms(self) -> dict[str, float]:
        return self.response.timings_ms if self.response else {}

    @property
    def insufficient(self) -> bool:
        return bool(self.answer and self.answer.insufficient)

    @property
    def valid_citations(self) -> int:
        return sum(len(s.citations) for s in self.answer.segments) if self.answer else 0

    @property
    def invalid_citations(self) -> int:
        return len(self.answer.invalid_citations) if self.answer else 0


def evaluate_answers(
    library_for: Callable[[Iterable[str]], ArticleSource],
    generator: LLM,
    questions: list[Question],
    *,
    k: int,
    check: bool = True,
    without_expected: bool = False,
    agent: AgentMode = "fallback",
    max_steps: int = 6,
    progress: Callable[[str], object] = print,
) -> list[AnswerResult]:
    """Answers every question and records what happened.

    `library_for(exclude)` gives the search/read source with those articles hidden.
    """
    results = []
    for n, q in enumerate(questions, start=1):
        # Without the expected articles: they are hidden from the initial search and also from
        # the agent's tools. The right outcome is then "not enough".
        library = library_for(q.expected if without_expected else ())
        r = AnswerResult(q, [])
        t = time.perf_counter()
        try:
            r.response = respond(
                q.question,
                library,
                generator,
                k=k,
                check=check,
                agent=agent,
                max_steps=max_steps,
            )
            r.answer = r.response.answer
            r.initial_ids = [a.id for a in r.response.initial]
            r.context_ids = [a.id for a in r.response.articles]
            r.cited = r.answer.cited_ids
        except GenerationError as e:
            r.error = str(e)
        r.seconds = time.perf_counter() - t
        results.append(r)
        status = (
            r.error
            or ("refused" if r.answer and r.answer.refused else "")
            or (
                ("agent · " if r.agent_used else "")
                + (
                    "flagged as not enough"
                    if r.insufficient
                    else f"{r.valid_citations} citations, {r.invalid_citations} invented"
                )
            )
        )
        progress(f"[{n}/{len(questions)}] {r.seconds:.1f} s · {status}")
    return results


def summary(results: list[AnswerResult]) -> dict:
    ok = [r for r in results if r.answer and not r.answer.refused]
    answered = [r for r in ok if not r.insufficient]
    # Split by whether the expected article came in the initial search, so the figures compare
    # the same way with and without the agent.
    reachable = [r for r in ok if r.expected_in_initial]
    unreachable = [r for r in ok if not r.expected_in_initial]
    with_agent = [r for r in ok if r.agent_used]
    valid = sum(r.valid_citations for r in ok)
    invalid = sum(r.invalid_citations for r in ok)
    times = [r.seconds for r in ok]
    checks = [r.timings_ms["check"] / 1000 for r in ok if "check" in r.timings_ms]
    research = [r.research for r in with_agent if r.research]

    def share(group, condition):
        return sum(1 for r in group if condition(r)) / len(group) if group else None

    return {
        "questions": len(results),
        "errors": sum(1 for r in results if not r.answer),
        "refused": sum(1 for r in results if r.answer and r.answer.refused),
        "answered": len(answered),
        "with_citations": share(answered, lambda r: r.valid_citations),
        "valid_citations": valid,
        "invented_citations": invalid,
        "invented_share": invalid / (valid + invalid) if valid + invalid else 0.0,
        # The expected article came in the initial search.
        "expected_present": len(reachable),
        "cites_expected": share(reachable, lambda r: r.cites_expected),
        "alarm_with_expected": share(reachable, lambda r: r.insufficient),  # false alarms
        # It didn't: ideally it is recovered (agent) or flagged; answering without it is bad.
        "expected_missing": len(unreachable),
        "recovered": sum(1 for r in unreachable if r.cites_expected),
        "alarm_without_expected": share(unreachable, lambda r: r.insufficient),
        "answered_without_expected": sum(
            1 for r in unreachable if not r.insufficient and not r.cites_expected
        ),
        "agent_used": len(with_agent),
        "agent_with_rule": sum(1 for x in research if x.sufficient),
        "agent_median_s": (statistics.median(x.seconds for x in research) if research else None),
        "check_median_s": statistics.median(checks) if checks else None,
        "latency_median_s": statistics.median(times) if times else 0.0,
        "latency_max_s": max(times) if times else 0.0,
    }


def to_markdown(
    results: list[AnswerResult],
    model: str,
    provider: str,
    k: int,
    check: bool = True,
    without_expected: bool = False,
    agent: str = "fallback",
) -> str:
    s = summary(results)
    setup = [
        f"Provider `{provider}`",
        f"{s['questions']} questions",
        f"{k} context articles",
        "context check " + ("on" if check else "off"),
        # Without the check, the agent only runs with `always`.
        f"agent `{agent}`" if check or agent == "always" else "no agent",
    ]
    if without_expected:
        setup.append("**expected articles hidden (search and agent)**")
    flag = " --without-expected" if without_expected else ""
    seconds = lambda v: "—" if v is None else f"{v:.1f} s"  # noqa: E731
    lines = [
        f"# Answer evaluation: `{model}`",
        "",
        " · ".join(setup) + f". Generated with `rgpd-rag eval-answers{flag}`.",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Answers with an error | {s['errors']} |",
        f"| Refused by the model | {s['refused']} |",
        f"| Answered / “not enough” | {s['answered']} / "
        f"{s['questions'] - s['errors'] - s['refused'] - s['answered']} |",
        f"| Answered with at least one citation | {pct(s['with_citations'])} |",
        f"| Valid / invented citations | {s['valid_citations']} / {s['invented_citations']} |",
        f"| **Expected article in the initial search ({s['expected_present']})** | |",
        f"| · cites it | {pct(s['cites_expected'])} |",
        f"| · “not enough” (false alarm) | {pct(s['alarm_with_expected'])} |",
        f"| **Expected article not in the initial search ({s['expected_missing']})** | |",
        f"| · recovered: cites it anyway (agent) | {s['recovered']} |",
        f"| · “not enough” | {pct(s['alarm_without_expected'])} |",
        f"| · answered without it (may mislead) | {s['answered_without_expected']} |",
        f"| Agent used / found a rule | {s['agent_used']} / {s['agent_with_rule']} |",
        f"| Total time, median / max | {seconds(s['latency_median_s'])} / "
        f"{seconds(s['latency_max_s'])} |",
        f"| Context check, median | {seconds(s['check_median_s'])} |",
        f"| Agent, median | {seconds(s['agent_median_s'])} |",
        "",
        "## Answers",
        "",
    ]
    for r in results:
        q = r.question
        lines.append(f"### {q.question}")
        lines.append("")
        lines.append(
            f"Expected: {', '.join(q.expected)} · in the search: "
            f"{'yes' if r.expected_in_initial else 'no'} · cited: "
            f"{'yes' if r.cites_expected else 'no'} · "
            + ("**“not enough”** · " if r.insufficient else "")
            + f"{r.seconds:.1f} s"
        )
        lines.append("")
        if r.response and r.response.discarded:
            lines.append("Initial answer discarded: it only cited recitals.")
            lines.append("")
        if r.research:
            lines.append("Agent:")
            lines.extend(f"- `{st.tool}` {_args(st.args)} → {st.result}" for st in r.research.steps)
            lines.append("")
        if r.error:
            lines.append(f"> Error: {r.error}")
        elif r.answer:
            lines.append("> " + _with_marks(r.answer).replace("\n", "\n> "))
            if r.answer.invalid_citations:
                lines.append("")
                lines.append(f"Dropped citations: {', '.join(r.answer.invalid_citations)}")
        lines.append("")
    return "\n".join(lines)


def _args(args: dict) -> str:
    return ", ".join(f"{k}: {v}" for k, v in args.items())


def pct(value: float | None) -> str:
    return "—" if value is None else f"{value:.0%}"


def _with_marks(answer: Answer) -> str:
    out = []
    for seg in answer.segments:
        marks = "".join(f"[{c.article_id} §{c.start_block + 1}]" for c in seg.citations)
        out.append(seg.text + marks)
    return re.sub(r"\n{3,}", "\n\n", "".join(out)).strip()


def report_name(
    model: str, check: bool = True, without_expected: bool = False, agent: str = "fallback"
) -> str:
    name = "answers-" + re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")
    name += "" if check else "-no-check"
    name += "" if agent == "fallback" else f"-agent-{agent}"
    name += "-without-expected" if without_expected else ""
    return name + ".md"
