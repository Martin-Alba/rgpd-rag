"""Evaluación de la generación: cómo usa cada modelo el contexto que recibe.

Usa las mismas preguntas que la evaluación de recuperación. Para cada una recupera los
artículos, genera la respuesta con el modelo configurado y mide:

- **Con citas:** % de respuestas con al menos una cita válida.
- **Citas inventadas:** citas que no corresponden a ningún apartado enviado. Con Claude es 0
  por construcción; con modelos sin citas nativas se detectan y se descartan.
- **Cita el artículo esperado:** de las preguntas en las que algún artículo esperado llegó al
  contexto, % de respuestas que lo citan. Separa los fallos del modelo de los de la búsqueda.
- **Latencia** de la generación (mediana y máxima).
- **Comprobación previa** (`CONTEXT_CHECK`, ver coverage.py): cuántas respuestas se marcan como
  «los artículos no bastan». Cuando el artículo esperado está en el contexto, es una falsa
  alarma; cuando no está, es un acierto.

Con `--sin-esperado` se quitan a propósito del contexto los artículos esperados (se rellena con
los siguientes de la búsqueda). Así hay un caso negativo por pregunta para medir si la
comprobación detecta que el contexto no basta, no solo los pocos fallos reales de la búsqueda.

No mide si cada frase dice lo mismo que el apartado citado: para eso haría falta revisarlas a
mano o con un modelo evaluador. Por eso el informe incluye las respuestas completas.
"""

from __future__ import annotations

import re
import statistics
import time
from dataclasses import dataclass, field

from .evaluate import Question
from .generation import Answer, GenerationError
from .library import Library
from .pipeline import AgentMode, Response, respond
from .providers import Generator
from .retrieval import Retriever


@dataclass
class AnswerResult:
    question: Question
    context_ids: list[str]  # artículos con los que se respondió (o se intentó)
    initial_ids: list[str] = field(default_factory=list)  # los que trajo la búsqueda
    response: Response | None = None
    answer: Answer | None = None
    seconds: float = 0.0
    error: str = ""
    cited: list[str] = field(default_factory=list)

    @property
    def expected_in_context(self) -> bool:
        return any(e in self.context_ids for e in self.question.esperados)

    @property
    def cites_expected(self) -> bool:
        return any(e in self.cited for e in self.question.esperados)

    @property
    def expected_in_initial(self) -> bool:
        return any(e in self.initial_ids for e in self.question.esperados)

    @property
    def agent_used(self) -> bool:
        return bool(self.response and self.response.research)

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
    retriever: Retriever,
    generator: Generator,
    questions: list[Question],
    k: int,
    mode: str = "dense",
    check: bool = True,
    without_expected: bool = False,
    agent: AgentMode = "fallback",
    max_steps: int = 6,
    progress=print,
) -> list[AnswerResult]:
    results = []
    for n, q in enumerate(questions, start=1):
        # Sin los esperados: se ocultan a la búsqueda inicial y también a las herramientas
        # del agente. Lo correcto entonces es acabar en «no bastan».
        library = Library(retriever, mode, q.esperados if without_expected else ())
        r = AnswerResult(q, [])
        t = time.perf_counter()
        try:
            r.response = respond(q.pregunta, library, generator, k, check, agent, max_steps)
            r.answer = r.response.answer
            r.initial_ids = [a.id for a in r.response.initial]
            r.context_ids = [a.id for a in r.response.articles]
            r.cited = r.answer.cited_ids
        except GenerationError as e:
            r.error = str(e)
        r.seconds = time.perf_counter() - t
        results.append(r)
        status = r.error or (
            ("agente · " if r.agent_used else "")
            + (
                "marcada como insuficiente"
                if r.insufficient
                else f"{r.valid_citations} citas, {r.invalid_citations} inventadas"
            )
        )
        progress(f"[{n}/{len(questions)}] {r.seconds:.1f} s · {status}")
    return results


def summary(results: list[AnswerResult]) -> dict:
    ok = [r for r in results if r.answer and not r.answer.refused]
    answered = [r for r in ok if not r.insufficient]
    # Se separa por si el artículo esperado llegó en la búsqueda inicial, así las cifras se
    # comparan igual con y sin agente.
    reachable = [r for r in ok if r.expected_in_initial]
    unreachable = [r for r in ok if not r.expected_in_initial]
    with_agent = [r for r in ok if r.agent_used]
    valid = sum(r.valid_citations for r in ok)
    invalid = sum(r.invalid_citations for r in ok)
    times = [r.seconds for r in ok]
    checks = [r.response.timings_ms["check"] / 1000 for r in ok if "check" in r.response.timings_ms]

    def share(group, condition):
        return sum(1 for r in group if condition(r)) / len(group) if group else None

    return {
        "preguntas": len(results),
        "errores": len(results) - len(ok),
        "respondidas": len(answered),
        "con_citas": share(answered, lambda r: r.valid_citations),
        "citas_validas": valid,
        "citas_inventadas": invalid,
        "pct_inventadas": invalid / (valid + invalid) if valid + invalid else 0.0,
        # El artículo esperado llegó en la búsqueda inicial.
        "esperado_en_contexto": len(reachable),
        "cita_esperado": share(reachable, lambda r: r.cites_expected),
        "alarma_con_esperado": share(reachable, lambda r: r.insufficient),  # falsas alarmas
        # No llegó: lo ideal es recuperarlo (agente) o avisar; lo malo es responder sin él.
        "sin_esperado": len(unreachable),
        "recuperadas": sum(1 for r in unreachable if r.cites_expected),
        "alarma_sin_esperado": share(unreachable, lambda r: r.insufficient),
        "respondidas_sin_esperado": sum(
            1 for r in unreachable if not r.insufficient and not r.cites_expected
        ),
        "agente_usado": len(with_agent),
        "agente_con_regla": sum(1 for r in with_agent if r.response.research.sufficient),
        "agente_mediana_s": (
            statistics.median(r.response.research.seconds for r in with_agent)
            if with_agent
            else None
        ),
        "comprobacion_mediana_s": statistics.median(checks) if checks else None,
        "latencia_mediana_s": statistics.median(times) if times else 0.0,
        "latencia_max_s": max(times) if times else 0.0,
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
        f"Proveedor `{provider}`",
        f"{s['preguntas']} preguntas",
        f"{k} artículos de contexto",
        "comprobación previa " + ("activada" if check else "desactivada"),
        # Sin comprobación, el agente solo se activa con `always`.
        f"agente `{agent}`" if check or agent == "always" else "sin agente",
    ]
    if without_expected:
        setup.append("**artículos esperados ocultos (búsqueda y agente)**")
    flag = " --sin-esperado" if without_expected else ""
    seconds = lambda v: "—" if v is None else f"{v:.1f} s"  # noqa: E731
    lines = [
        f"# Evaluación de la generación: `{model}`",
        "",
        " · ".join(setup) + f". Generado con `rgpd-rag eval-answers{flag}`.",
        "",
        "| Métrica | Valor |",
        "|---|---|",
        f"| Respuestas con error | {s['errores']} |",
        f"| Respondidas / «no basta» | {s['respondidas']} / "
        f"{s['preguntas'] - s['errores'] - s['respondidas']} |",
        f"| Respondidas con al menos una cita | {pct(s['con_citas'])} |",
        f"| Citas válidas / inventadas | {s['citas_validas']} / {s['citas_inventadas']} |",
        f"| **Con el artículo esperado en la búsqueda inicial ({s['esperado_en_contexto']})** | |",
        f"| · lo cita | {pct(s['cita_esperado'])} |",
        f"| · «no basta» (falsa alarma) | {pct(s['alarma_con_esperado'])} |",
        f"| **Sin el artículo esperado en la búsqueda inicial ({s['sin_esperado']})** | |",
        f"| · recuperada: lo cita igualmente (agente) | {s['recuperadas']} |",
        f"| · «no basta» | {pct(s['alarma_sin_esperado'])} |",
        f"| · respondida sin él (puede engañar) | {s['respondidas_sin_esperado']} |",
        f"| Agente usado / encontró regla | {s['agente_usado']} / {s['agente_con_regla']} |",
        f"| Tiempo total, mediana / máximo | {seconds(s['latencia_mediana_s'])} / "
        f"{seconds(s['latencia_max_s'])} |",
        f"| Comprobación, mediana | {seconds(s['comprobacion_mediana_s'])} |",
        f"| Agente, mediana | {seconds(s['agente_mediana_s'])} |",
        "",
        "## Respuestas",
        "",
    ]
    for r in results:
        q = r.question
        lines.append(f"### {q.pregunta}")
        lines.append("")
        lines.append(
            f"Esperados: {', '.join(q.esperados)} · en la búsqueda: "
            f"{'sí' if r.expected_in_initial else 'no'} · citado: "
            f"{'sí' if r.cites_expected else 'no'} · "
            + ("**«no basta»** · " if r.insufficient else "")
            + f"{r.seconds:.1f} s"
        )
        lines.append("")
        if r.response and r.response.discarded:
            lines.append("Respuesta inicial descartada: solo citaba considerandos.")
            lines.append("")
        if r.agent_used:
            lines.append("Agente:")
            lines.extend(
                f"- `{st.tool}` {_args(st.args)} → {st.result}" for st in r.response.research.steps
            )
            lines.append("")
        if r.error:
            lines.append(f"> Error: {r.error}")
        elif r.answer:
            lines.append("> " + _with_marks(r.answer).replace("\n", "\n> "))
            if r.answer.invalid_citations:
                lines.append("")
                lines.append(f"Citas descartadas: {', '.join(r.answer.invalid_citations)}")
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
    name = "generacion-" + re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")
    name += "" if check else "-sin-comprobacion"
    name += "" if agent == "fallback" else f"-agente-{agent}"
    name += "-sin-esperado" if without_expected else ""
    return name + ".md"
