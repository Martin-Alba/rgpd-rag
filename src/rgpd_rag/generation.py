"""Answer generation with Claude, citing the exact paragraph.

Each retrieved article is sent as a `search_result` block with one text block per paragraph.
With citations enabled, Claude returns the answer as text spans, and each span says which
paragraphs back it (`search_result_location`). The API builds the citation from the blocks it
was sent: the model cannot make up an article that wasn't in the context.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field

import anthropic

from .sources import Article

SYSTEM_PROMPT = """\
Respondes preguntas sobre protección de datos en España a partir de los artículos del \
RGPD y de la LOPDGDD que acompañan a cada pregunta.

- Apoya cada afirmación en esos artículos. Las citas se añaden solas a partir de lo que uses.
- Si los artículos no bastan para responder, dilo y explica qué falta. No completes con \
conocimiento propio ni con otras normas.
- Cuando la LOPDGDD concreta o adapta lo que dice el RGPD, explica las dos cosas.
- Escribe en español claro, para alguien que no es jurista, y ve al grano. La interfaz ya \
avisa de que esto no es asesoramiento jurídico; no lo repitas."""

# Server-side fallbacks: if a safety classifier refuses the request, the API retries it
# with the fallback model Anthropic recommends, within the same call.
FALLBACK_BETA = "server-side-fallback-2026-07-01"


@dataclass
class Citation:
    article_id: str
    title: str
    cited_text: str
    start_block: int
    end_block: int


@dataclass
class Segment:
    text: str
    citations: list[Citation] = field(default_factory=list)


@dataclass
class Answer:
    segments: list[Segment]
    model: str
    refused: bool = False
    input_tokens: int = 0
    output_tokens: int = 0
    # Citations the model wrote that don't match any paragraph sent. Always empty with Claude
    # (the API builds the citations); with local models they are discarded here.
    invalid_citations: list[str] = field(default_factory=list)
    # The pre-check (coverage.py) found the articles aren't enough: no answer was generated
    # and `missing` explains what is missing.
    insufficient: bool = False
    missing: str = ""

    @property
    def text(self) -> str:
        return "".join(s.text for s in self.segments)

    @property
    def cited_ids(self) -> list[str]:
        return list(dict.fromkeys(c.article_id for s in self.segments for c in s.citations))


def build_search_results(articles: list[Article]) -> list[dict]:
    return [
        {
            "type": "search_result",
            "source": a.id,
            "title": f"{a.title} ({a.context})" if a.context else a.title,
            "content": [{"type": "text", "text": p} for p in a.paragraphs],
            "citations": {"enabled": True},
        }
        for a in articles
    ]


def build_request(model: str, question: str, articles: list[Article]) -> dict:
    return {
        "model": model,
        "max_tokens": 16000,
        "system": SYSTEM_PROMPT,
        "output_config": {"effort": "medium"},
        "betas": [FALLBACK_BETA],
        "fallbacks": "default",
        "messages": [
            {
                "role": "user",
                "content": [*build_search_results(articles), {"type": "text", "text": question}],
            }
        ],
    }


def parse_response(response) -> Answer:
    usage = getattr(response, "usage", None)
    answer = Answer(
        segments=[],
        model=response.model,
        refused=response.stop_reason == "refusal",
        input_tokens=getattr(usage, "input_tokens", 0) or 0,
        output_tokens=getattr(usage, "output_tokens", 0) or 0,
    )
    if answer.refused:
        return answer
    for block in response.content:
        if block.type != "text":
            continue
        citations = [
            Citation(
                article_id=c.source,
                title=c.title,
                cited_text=c.cited_text,
                start_block=c.start_block_index,
                end_block=c.end_block_index,
            )
            for c in (block.citations or [])
            if c.type == "search_result_location"
        ]
        answer.segments.append(Segment(block.text, citations))
    return answer


class GenerationError(RuntimeError):
    """Failure while generating the answer, with the HTTP status the API should return."""

    def __init__(self, message: str, status_code: int = 502):
        super().__init__(message)
        self.status_code = status_code


class MissingCredentials(GenerationError):
    """No Claude API key is configured."""

    def __init__(self, message: str):
        super().__init__(message, 503)


def answer_question(
    client: anthropic.Anthropic, model: str, question: str, articles: list[Article]
) -> Answer:
    try:
        response = client.beta.messages.create(**build_request(model, question, articles))
    except TypeError as e:
        # Without ANTHROPIC_API_KEY, the SDK fails with a TypeError while building headers.
        if "authentication" in str(e).lower():
            raise MissingCredentials(
                "Falta la clave de la API de Claude: define ANTHROPIC_API_KEY (ver .env.example)."
            ) from e
        raise
    return parse_response(response)


@contextmanager
def claude_errors() -> Iterator[None]:
    """Translates Anthropic SDK errors into `GenerationError`."""
    try:
        yield
    except TypeError as e:
        if "authentication" in str(e).lower():
            raise MissingCredentials(
                "Falta la clave de la API de Claude: define ANTHROPIC_API_KEY (ver .env.example)."
            ) from e
        raise
    except anthropic.AuthenticationError as e:
        raise GenerationError(
            "La clave de la API de Claude no es válida (ANTHROPIC_API_KEY).", 503
        ) from e
    except anthropic.RateLimitError as e:
        raise GenerationError(
            "Demasiadas peticiones a la API de Claude. Prueba en unos segundos.", 429
        ) from e
    except anthropic.APIStatusError as e:
        status = 503 if e.status_code in (503, 529) else 502  # 529: overloaded
        raise GenerationError(f"Error de la API de Claude ({e.status_code}).", status) from e
    except anthropic.APITimeoutError as e:  # before APIConnectionError: it's a subclass of it
        raise GenerationError("La API de Claude no respondió a tiempo.", 504) from e
    except anthropic.APIConnectionError as e:
        raise GenerationError("No se pudo conectar con la API de Claude.") from e


class ClaudeGenerator:
    """Generates with the Claude API."""

    def __init__(self, model: str, client: anthropic.Anthropic | None = None):
        self.model = model
        self.client = client or anthropic.Anthropic()

    def answer(self, question: str, articles: list[Article]) -> Answer:
        with claude_errors():
            return answer_question(self.client, self.model, question, articles)

    def check(self, question: str, articles: list[Article]) -> str:
        """Asks whether the articles are enough (see coverage.py). Returns the raw text."""
        from .context import build_context
        from .coverage import CHECK_INSTRUCTION

        with claude_errors():
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                system=SYSTEM_PROMPT,
                output_config={"effort": "low"},
                messages=[
                    {
                        "role": "user",
                        "content": f"{build_context(articles)}\n\nPregunta: {question}"
                        f"\n\n{CHECK_INSTRUCTION}",
                    }
                ],
            )
        return "".join(b.text for b in response.content if b.type == "text")

    def agent_session(self, system: str, user: str, tools: list[dict]) -> ClaudeAgentSession:
        return ClaudeAgentSession(self, system, user, tools)


class ClaudeAgentSession:
    """Tool-use conversation in Claude's format (`tool_use` and `tool_result`)."""

    def __init__(self, gen: ClaudeGenerator, system: str, user: str, tools: list[dict]):
        self.gen = gen
        self.system = system
        self.messages: list[dict] = [{"role": "user", "content": user}]
        self.tools = [
            {"name": t["name"], "description": t["description"], "input_schema": t["parameters"]}
            for t in tools
        ]
        self.input_tokens = 0
        self.output_tokens = 0

    def next(self):
        from .agent import ToolCall

        with claude_errors():
            response = self.gen.client.messages.create(
                model=self.gen.model,
                max_tokens=4000,
                system=self.system,
                tools=self.tools,
                output_config={"effort": "low"},
                messages=self.messages,
            )
        self.input_tokens += response.usage.input_tokens
        self.output_tokens += response.usage.output_tokens
        self.messages.append({"role": "assistant", "content": response.content})
        text = "".join(b.text for b in response.content if b.type == "text")
        calls = [
            ToolCall(b.id, b.name, dict(b.input)) for b in response.content if b.type == "tool_use"
        ]
        return text, calls

    def add_results(self, results) -> None:
        self.messages.append(
            {
                "role": "user",
                "content": [
                    {"type": "tool_result", "tool_use_id": call.id, "content": output}
                    for call, output in results
                ],
            }
        )

    def add_user(self, text: str) -> None:
        self.messages.append({"role": "user", "content": text})
