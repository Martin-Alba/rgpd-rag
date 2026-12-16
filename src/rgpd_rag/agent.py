"""Search agent: when the automatic search doesn't bring the rule, the agent looks for it.

See docs/agent-and-mcp.md. The agent researches but doesn't answer: it finishes by choosing
articles and naming the paragraph that contains the rule, and the usual code writes the answer.
The loop is our own (not the SDK's tool runner) so it works the same with Claude and with
OpenAI-compatible servers; each provider supplies a minimal `AgentSession`.

The prompts, tools and tool output stay in Spanish, like the corpus and the answers.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from typing import Any, Protocol

from .context import build_context, tag
from .coverage import is_normative
from .library import Library, format_read, format_search, normalize_id
from .sources import Article

MAX_READ_PER_CALL = 4
MAX_CHOSEN = 6
# Text read, accumulated over the conversation (~7,000 tokens). Local servers silently cut
# whatever exceeds their context (Ollama: 16,384 tokens with Gemma): without this cap, the
# model would lose the start of the conversation without anyone noticing.
MAX_READ_CHARS = 24_000
# Stop when the agent goes round in circles: after PATIENCE steps in a row that bring nothing
# new (a search with no new article in its top NEW_IN_TOP results, or a read that adds no text).
# Without this, with the expected articles hidden, it ran out of all 6 steps in 19 of 24
# investigations, mostly rephrasing the same search or re-reading an article that wasn't found.
# Simulated on five recorded runs before choosing it: it never fired on the ones the agent
# solved in the normal context, and it stopped about half of the hidden-article ones early.
NEW_IN_TOP = 3
PATIENCE = 2

TOOLS: list[dict[str, Any]] = [
    {
        "name": "buscar",
        "description": (
            "Busca en el RGPD y la LOPDGDD por significado. Devuelve ids y títulos, no el "
            "texto. Escribe la consulta con términos jurídicos (por ejemplo «licitud del "
            "tratamiento» o «categorías especiales de datos»), no con las palabras de la "
            "pregunta."
        ),
        "parameters": {
            "type": "object",
            "properties": {"consulta": {"type": "string"}},
            "required": ["consulta"],
        },
    },
    {
        "name": "leer",
        "description": (
            f"Devuelve el texto completo de hasta {MAX_READ_PER_CALL} artículos, con una "
            "etiqueta por apartado, por ejemplo [RGPD-art-6.1]. Acepta ids como RGPD-art-6, "
            "RGPD-cons-46, LOPDGDD-art-7 o LOPDGDD-da-17."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "ids": {
                    "type": "array",
                    "items": {"type": "string"},
                    "maxItems": MAX_READ_PER_CALL,
                },
            },
            "required": ["ids"],
        },
    },
    {
        "name": "terminar",
        "description": (
            "Termina la investigación. Llámala en cuanto hayas leído la regla que responde a "
            "la pregunta, o cuando tras varios intentos no la encuentres (regla vacía)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "regla": {
                    "type": "string",
                    "description": (
                        "Etiqueta del apartado que contiene la regla, por ejemplo "
                        "RGPD-art-6.1. Vacía si no la has encontrado."
                    ),
                },
                "articulos": {
                    "type": "array",
                    "items": {"type": "string"},
                    "maxItems": MAX_CHOSEN,
                    "description": "Ids de los artículos leídos con los que se debe responder.",
                },
                "falta": {
                    "type": "string",
                    "description": "Si no hay regla: qué información no has encontrado.",
                },
            },
            "required": ["regla", "articulos"],
        },
    },
]

SYSTEM_PROMPT = """\
Investigas preguntas sobre protección de datos en España en el RGPD y la LOPDGDD. No \
respondes la pregunta: encuentras el artículo que contiene la regla que la responde.

- Piensa qué artículo regula el caso. Si lo sabes (por ejemplo, la licitud del tratamiento \
está en el artículo 6 del RGPD), léelo directamente. Si no, búscalo con términos jurídicos.
- Lee antes de decidir: solo puedes elegir artículos que hayas leído.
- Los considerandos explican la norma, pero no son la regla.
- Cuando la LOPDGDD concrete el RGPD en ese punto, elige los dos.
- Llama a `terminar` en cuanto tengas la regla. Si no la encuentras, llama a `terminar` con \
la regla vacía: es mejor que elegir artículos que no responden."""


@dataclass
class ToolCall:
    id: str
    name: str
    args: dict[str, Any]


class AgentSession(Protocol):
    """Conversation with tools. Each provider implements it in its own format."""

    input_tokens: int
    output_tokens: int

    def next(self) -> tuple[str, list[ToolCall]]: ...

    def add_results(self, results: list[tuple[ToolCall, str]]) -> None: ...

    def add_user(self, text: str) -> None: ...


class AgentLLM(Protocol):
    model: str

    def agent_session(self, system: str, user: str, tools: list[dict]) -> AgentSession: ...


@dataclass
class Step:
    tool: str
    args: dict[str, Any]
    result: str  # one-line summary


@dataclass
class Research:
    articles: list[Article]
    rule: str = ""
    missing: str = ""
    steps: list[Step] = field(default_factory=list)
    seconds: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0

    @property
    def sufficient(self) -> bool:
        return bool(self.rule)


@dataclass
class _State:
    """What the agent has accumulated during one investigation."""

    read: dict[str, Article] = field(default_factory=dict)
    searched: set[str] = field(default_factory=set)
    chars: int = 0  # text read, to stay within `max_read_chars`
    seen: set[str] = field(default_factory=set)  # ids already shown in any search result
    idle: int = 0  # steps in a row that brought nothing new


def first_message(question: str, initial: list[Article], hint: str) -> str:
    text = f"Pregunta: {question}\n\nUna búsqueda automática trajo estos artículos:\n"
    text += format_search(initial)
    if hint:
        text += f"\n\nUna comprobación concluyó que no contienen la regla. Falta: {hint}"
    else:
        text += "\n\nPuede que no contengan la regla: compruébalo leyendo."
    return text


class Researcher:
    def __init__(
        self,
        library: Library,
        llm: AgentLLM,
        max_steps: int = 6,
        max_read_chars: int = MAX_READ_CHARS,
        patience: int = PATIENCE,
    ):
        self.library = library
        self.llm = llm
        self.max_steps = max_steps
        self.max_read_chars = max_read_chars
        self.patience = patience

    def research(self, question: str, initial: list[Article], hint: str = "") -> Research:
        t = time.perf_counter()
        session = self.llm.agent_session(
            SYSTEM_PROMPT, first_message(question, initial, hint), TOOLS
        )
        state = _State(seen={a.id for a in initial})
        read = state.read
        steps: list[Step] = []
        result: Research | None = None
        nudged = False
        stuck = False

        for turn in range(self.max_steps):
            _, calls = session.next()
            if not calls:
                if nudged:
                    break
                session.add_user("Usa las herramientas: `leer`, `buscar` o `terminar`.")
                nudged = True
                continue
            # Run the other calls first and `terminar` last, whatever order they came in: a
            # rule in an article read in this same turn must count as read.
            finish = next((c for c in calls if c.name == "terminar"), None)
            outputs = []
            for call in calls:
                if call.name == "terminar":
                    continue
                output, summary = self._run(call, state)
                steps.append(Step(call.name, call.args, summary))
                outputs.append((call, output))
            if finish is not None:
                result = self._finish(finish.args, read, steps)
                break
            if state.idle >= self.patience:
                stuck = True
                break
            left = self.max_steps - turn - 1
            note = (
                f"\n\n[Pasos restantes: {left}]"
                if left > 1
                else "\n\n[Último paso: llama a `terminar`.]"
            )
            outputs[-1] = (outputs[-1][0], outputs[-1][1] + note)
            session.add_results(outputs)

        if result is None and stuck:
            steps.append(Step("terminar", {}, "sin terminar: no encontraba nada nuevo"))
            result = Research(
                [],
                missing="el agente no encontró la regla: sus últimas búsquedas y lecturas no "
                "aportaban nada nuevo",
            )
        elif result is None:
            steps.append(Step("terminar", {}, "sin terminar: se agotaron los pasos"))
            result = Research([], missing="el agente no encontró la regla en los pasos que tenía")
        result.steps = steps
        result.seconds = time.perf_counter() - t
        result.input_tokens = session.input_tokens
        result.output_tokens = session.output_tokens
        return result

    def _run(self, call: ToolCall, state: _State) -> tuple[str, str]:
        read, searched = state.read, state.searched
        if call.name == "buscar":
            query = str(call.args.get("consulta", "")).strip()
            if not query:
                state.idle += 1
                return "Falta la consulta.", "consulta vacía"
            # Small models sometimes repeat the same search in a loop.
            if query.lower() in searched:
                state.idle += 1
                return (
                    "Ya hiciste esta búsqueda. Prueba con otros términos, lee un artículo "
                    "concreto o llama a `terminar`.",
                    "búsqueda repetida",
                )
            searched.add(query.lower())
            found = self.library.search(query)
            new = any(a.id not in state.seen for a in found[:NEW_IN_TOP])
            state.seen.update(a.id for a in found)
            output = format_search(found, read)
            if new:
                state.idle = 0
            else:
                state.idle += 1
                output += (
                    "\n\nNinguno de los primeros resultados es nuevo. Si la regla no aparece, "
                    "llama a `terminar` con la regla vacía."
                )
            return output, ", ".join(a.id for a in found) or "nada"
        if call.name == "leer":
            refs = _as_list(call.args.get("ids"))
            articles, missing = self.library.read(refs[:MAX_READ_PER_CALL])
            again = [a for a in articles if a.id in read]
            fits, over = [], []
            for a in (a for a in articles if a.id not in read):
                size = len(build_context([a]))
                if state.chars + size > self.max_read_chars:
                    over.append(a)
                    continue
                fits.append(a)
                state.chars += size
            read.update({a.id: a for a in fits})
            state.idle = 0 if fits else state.idle + 1

            parts = [format_read(fits, missing)] if fits or missing else []
            if again:  # don't repeat text that is already in the conversation
                ids = ", ".join(a.id for a in again)
                parts.append(f"Ya leídos antes (el texto está más arriba): {ids}.")
            if over:
                ids = ", ".join(a.id for a in over)
                parts.append(
                    f"No leídos por límite de contexto: {ids}. Elige entre lo ya leído y "
                    "llama a `terminar`."
                )
            summary = ", ".join(a.id for a in fits) or "nada nuevo"
            summary += f" (no encontrados: {', '.join(missing)})" if missing else ""
            summary += f" (límite de lectura: {', '.join(a.id for a in over)})" if over else ""
            return "\n\n".join(parts), summary
        state.idle += 1
        return f"Herramienta desconocida: {call.name}.", f"desconocida: {call.name}"

    def _finish(self, args: dict, read: dict[str, Article], steps: list[Step]) -> Research:
        raw_rule = str(args.get("regla") or "")
        tags = rule_tags(raw_rule)
        chosen_ids = [normalize_id(i) for i in _as_list(args.get("articulos"))]
        valid_tags = {tag(a, i) for a in read.values() for i in range(len(a.paragraphs))}
        grounded_tags = [t for t in tags if t in valid_tags and is_normative(t)]
        grounded = bool(grounded_tags)
        rule = grounded_tags[0] if grounded else ""

        chosen = [read[i] for i in dict.fromkeys(chosen_ids) if i in read]
        if grounded:  # the rule's articles go first, even if the agent didn't choose them
            rule_articles = [read[normalize_id(t)] for t in dict.fromkeys(grounded_tags)]
            rule_articles = list({a.id: a for a in rule_articles}.values())
            chosen = rule_articles + [a for a in chosen if a not in rule_articles]
        missing = str(args.get("falta") or "").strip()
        if raw_rule.strip() and not grounded:
            missing = missing or "la regla señalada no está en ningún artículo leído"
        steps.append(Step("terminar", args, f"regla: {', '.join(grounded_tags) or 'ninguna'}"))
        return Research(
            chosen[:MAX_CHOSEN] if grounded else [],
            rule if grounded else "",
            "" if grounded else missing or "el agente no encontró la regla",
        )


_RULE_TAG = re.compile(r"(?:RGPD|LOPDGDD)-[A-Za-z0-9-]+\.\d+")


def _as_list(value: Any) -> list[str]:
    """A list argument as the model sent it: a list, a single string, or something unusable."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, list | tuple):
        return [str(v) for v in value]
    return []


def rule_tags(text: str) -> list[str]:
    """Paragraph tags in the `regla` text: "[RGPD-art-9.1], RGPD-art-9.2" → both."""
    return list(dict.fromkeys(_RULE_TAG.findall(text)))
