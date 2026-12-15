"""Agente de búsqueda: cuando la búsqueda automática no trae la regla, la busca él.

Ver docs/agente-y-mcp.md. El agente investiga pero no responde: termina eligiendo artículos y
señalando el apartado que contiene la regla, y la respuesta la redacta el código de siempre.
El bucle es propio (no el tool runner del SDK) para que funcione igual con Claude y con
servidores compatibles con OpenAI; cada proveedor aporta una `AgentSession` mínima.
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
# Texto leído acumulado en la conversación (~7.000 tokens). Los servidores locales recortan en
# silencio lo que pasa de su contexto (Ollama, 16.384 tokens con Gemma): sin este tope, el
# modelo perdería el principio de la conversación sin que nadie se enterase.
MAX_READ_CHARS = 24_000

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
    """Conversación con herramientas. Cada proveedor la implementa con su formato."""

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
    result: str  # resumen de una línea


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
    """Lo que el agente lleva acumulado en una investigación."""

    read: dict[str, Article] = field(default_factory=dict)
    searched: set[str] = field(default_factory=set)
    chars: int = 0  # texto leído, para no pasar de `max_read_chars`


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
    ):
        self.library = library
        self.llm = llm
        self.max_steps = max_steps
        self.max_read_chars = max_read_chars

    def research(self, question: str, initial: list[Article], hint: str = "") -> Research:
        t = time.perf_counter()
        session = self.llm.agent_session(
            SYSTEM_PROMPT, first_message(question, initial, hint), TOOLS
        )
        state = _State()
        read = state.read
        steps: list[Step] = []
        result: Research | None = None
        nudged = False

        for turn in range(self.max_steps):
            _, calls = session.next()
            if not calls:
                if nudged:
                    break
                session.add_user("Usa las herramientas: `leer`, `buscar` o `terminar`.")
                nudged = True
                continue
            outputs = []
            for call in calls:
                if call.name == "terminar":
                    result = self._finish(call.args, read, steps)
                    break
                output, summary = self._run(call, state)
                steps.append(Step(call.name, call.args, summary))
                outputs.append((call, output))
            if result:
                break
            left = self.max_steps - turn - 1
            note = (
                f"\n\n[Pasos restantes: {left}]"
                if left > 1
                else "\n\n[Último paso: llama a `terminar`.]"
            )
            outputs[-1] = (outputs[-1][0], outputs[-1][1] + note)
            session.add_results(outputs)

        if result is None:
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
                return "Falta la consulta.", "consulta vacía"
            # Los modelos pequeños a veces repiten la misma búsqueda en bucle.
            if query.lower() in searched:
                return (
                    "Ya hiciste esta búsqueda. Prueba con otros términos, lee un artículo "
                    "concreto o llama a `terminar`.",
                    "búsqueda repetida",
                )
            searched.add(query.lower())
            found = self.library.search(query)
            return format_search(found, read), ", ".join(a.id for a in found) or "nada"
        if call.name == "leer":
            refs = call.args.get("ids") or []
            refs = [refs] if isinstance(refs, str) else [str(r) for r in refs]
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

            parts = [format_read(fits, missing)] if fits or missing else []
            if again:  # no repetir texto que ya está en la conversación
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
        return f"Herramienta desconocida: {call.name}.", f"desconocida: {call.name}"

    def _finish(self, args: dict, read: dict[str, Article], steps: list[Step]) -> Research:
        raw_rule = str(args.get("regla") or "")
        tags = rule_tags(raw_rule)
        chosen_ids = [normalize_id(str(i)) for i in args.get("articulos") or []]
        valid_tags = {tag(a, i) for a in read.values() for i in range(len(a.paragraphs))}
        grounded_tags = [t for t in tags if t in valid_tags and is_normative(t)]
        grounded = bool(grounded_tags)
        rule = grounded_tags[0] if grounded else ""

        chosen = [read[i] for i in dict.fromkeys(chosen_ids) if i in read]
        if grounded:  # los artículos de la regla van primero, aunque no los haya elegido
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


def rule_tags(text: str) -> list[str]:
    """Etiquetas de apartado en el texto de `regla`: «[RGPD-art-9.1], RGPD-art-9.2» → ambas."""
    return list(dict.fromkeys(_RULE_TAG.findall(text)))
