"""Answer generation with Claude, citing the exact paragraph.

Each retrieved article is sent as a `search_result` block with one text block per paragraph.
With citations enabled, Claude returns the answer as text spans, and each span says which
paragraphs back it (`search_result_location`). The API builds the citation from the blocks it
was sent: the model cannot make up an article that wasn't in the context.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

import anthropic
from anthropic.types import MessageParam, ToolParam

from rgpd_rag.answering.coverage import CHECK_INSTRUCTION
from rgpd_rag.corpus.context import build_context
from rgpd_rag.errors import (
    ConfigError,
    GenerationError,
    MissingCredentials,
    ModelTimeout,
    ModelUnavailable,
    RateLimited,
)
from rgpd_rag.models import Answer, Article, Citation, Segment, ToolCall, UsageMeter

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


def answer_question(
    client: anthropic.Anthropic, model: str, question: str, articles: list[Article]
) -> Answer:
    response = client.beta.messages.create(**build_request(model, question, articles))
    return parse_response(response)


@contextmanager
def claude_errors() -> Iterator[None]:
    """Translates Anthropic SDK errors into this package's errors (errors.py)."""
    try:
        yield
    except TypeError as e:
        # Without ANTHROPIC_API_KEY, the SDK fails with a TypeError while building headers.
        if "authentication" in str(e).lower():
            raise MissingCredentials(
                "Falta la clave de la API de Claude: define ANTHROPIC_API_KEY (ver .env.example)."
            ) from e
        raise
    except anthropic.AuthenticationError as e:
        raise ConfigError("La clave de la API de Claude no es válida (ANTHROPIC_API_KEY).") from e
    except anthropic.RateLimitError as e:
        raise RateLimited(
            "Demasiadas peticiones a la API de Claude. Prueba en unos segundos."
        ) from e
    except anthropic.APIStatusError as e:
        error = ModelUnavailable if e.status_code in (503, 529) else GenerationError  # 529: busy
        raise error(f"Error de la API de Claude ({e.status_code}).") from e
    except anthropic.APITimeoutError as e:  # before APIConnectionError: it's a subclass of it
        raise ModelTimeout("La API de Claude no respondió a tiempo.") from e
    except anthropic.APIConnectionError as e:
        raise GenerationError("No se pudo conectar con la API de Claude.") from e


class ClaudeGenerator:
    """Generates with the Claude API."""

    def __init__(self, model: str, client: anthropic.Anthropic | None = None, timeout: float = 120):
        self.model = model
        self.client = client or anthropic.Anthropic(timeout=timeout)
        # Called with (input, output) tokens after every model response: the API's daily budget.
        self.on_usage: UsageMeter | None = None

    def count(self, response) -> None:
        usage = getattr(response, "usage", None)
        if self.on_usage and usage is not None:
            self.on_usage(usage.input_tokens or 0, usage.output_tokens or 0)

    def answer(self, question: str, articles: list[Article]) -> Answer:
        with claude_errors():
            answer = answer_question(self.client, self.model, question, articles)
        if self.on_usage:
            self.on_usage(answer.input_tokens, answer.output_tokens)
        return answer

    def check(self, question: str, articles: list[Article]) -> str:
        """Asks whether the articles are enough (answering/coverage.py). Returns the raw text."""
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
        self.count(response)
        return "".join(b.text for b in response.content if b.type == "text")

    def agent_session(self, system: str, user: str, tools: list[dict]) -> ClaudeAgentSession:
        return ClaudeAgentSession(self, system, user, tools)


class ClaudeAgentSession:
    """Tool-use conversation in Claude's format (`tool_use` and `tool_result`)."""

    def __init__(self, gen: ClaudeGenerator, system: str, user: str, tools: list[dict]):
        self.gen = gen
        self.system = system
        self.messages: list[MessageParam] = [{"role": "user", "content": user}]
        self.tools: list[ToolParam] = [
            {"name": t["name"], "description": t["description"], "input_schema": t["parameters"]}
            for t in tools
        ]
        self.input_tokens = 0
        self.output_tokens = 0

    def next(self) -> tuple[str, list[ToolCall]]:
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
        self.gen.count(response)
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
