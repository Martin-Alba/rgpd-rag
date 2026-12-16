"""The data types and interfaces shared by every layer.

Legal text, answers with citations and tool calls, plus the interfaces the language models
implement (`LLM`, `AgentSession`). They live here, with no dependencies, so that the parsers,
the providers, the agent and the API can all use them without importing each other.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass
class Article:
    """A citable unit: article, recital or provision."""

    id: str  # stable, e.g. "RGPD-art-9", "RGPD-cons-47", "LOPDGDD-da-2"
    law: str  # "RGPD" | "LOPDGDD"
    kind: str  # "articulo" | "considerando" | "disposicion"
    number: str  # "9", "47", "adicional primera"...
    heading: str  # "Artículo 9. Tratamiento de categorías especiales de datos personales."
    context: str  # chapter / title it belongs to
    url: str
    paragraphs: list[str] = field(default_factory=list)

    @property
    def title(self) -> str:
        return f"{self.law} · {self.heading}"

    @property
    def text(self) -> str:
        return "\n".join(self.paragraphs)


@dataclass
class Citation:
    article_id: str
    title: str
    cited_text: str
    start_block: int  # first cited paragraph (0-based)
    end_block: int  # one past the last cited paragraph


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
    # The pre-check (answering/coverage.py) found the articles aren't enough: no answer was
    # generated and `missing` explains what is missing.
    insufficient: bool = False
    missing: str = ""

    @property
    def text(self) -> str:
        return "".join(s.text for s in self.segments)

    @property
    def cited_ids(self) -> list[str]:
        return list(dict.fromkeys(c.article_id for s in self.segments for c in s.citations))


@dataclass
class ToolCall:
    """A tool call requested by the model in an agent session."""

    id: str
    name: str
    args: dict[str, Any]


# Receives (input_tokens, output_tokens) after each model response.
UsageMeter = Callable[[int, int], None]


class AgentSession(Protocol):
    """A conversation with tools. Each provider implements it in its own format."""

    input_tokens: int
    output_tokens: int

    def next(self) -> tuple[str, list[ToolCall]]: ...

    def add_results(self, results: list[tuple[ToolCall, str]]) -> None: ...

    def add_user(self, text: str) -> None: ...


class AgentModel(Protocol):
    """What the agent needs from a model: tool-use sessions."""

    model: str

    def agent_session(self, system: str, user: str, tools: list[dict]) -> AgentSession: ...


class LLM(AgentModel, Protocol):
    """A language model as the pipeline uses it: answer, pre-check and agent sessions.

    Implemented by `ClaudeGenerator` (llm/claude.py) and `OpenAICompatibleGenerator`.
    """

    # Called with the tokens of every model response (answers, pre-checks, agent steps).
    on_usage: UsageMeter | None

    def answer(self, question: str, articles: list[Article]) -> Answer: ...

    def check(self, question: str, articles: list[Article]) -> str: ...
