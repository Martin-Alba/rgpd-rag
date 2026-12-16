"""Generation with any server compatible with the OpenAI API (`/v1/chat/completions`).

Works with local models (Ollama, LM Studio, llama.cpp, mlx-lm) and with cloud APIs that use
the same format (Groq, OpenRouter…).

These models have no native citations like Claude. Each paragraph is sent with a tag
(`[RGPD-art-33.1]`), the model is asked to copy it after each sentence and, when the answer
arrives, the code checks that each tag exists in the context that was sent. Tags that don't
exist are discarded and counted in `Answer.invalid_citations`: the guarantee the API gives
with Claude is given here by this code.
"""

from __future__ import annotations

import json
import re

import httpx

from rgpd_rag.answering.coverage import CHECK_INSTRUCTION
from rgpd_rag.corpus.context import build_context
from rgpd_rag.corpus.ids import ID, paragraph_index
from rgpd_rag.errors import (
    ConfigError,
    GenerationError,
    ModelTimeout,
    ModelUnavailable,
    RateLimited,
)
from rgpd_rag.models import Answer, Article, Citation, Segment, ToolCall, UsageMeter

SYSTEM_PROMPT = """\
Respondes preguntas sobre protección de datos en España a partir de los apartados del RGPD y \
de la LOPDGDD que acompañan a cada pregunta. Cada apartado empieza con una etiqueta entre \
corchetes, por ejemplo [RGPD-art-33.1].

- Detrás de cada frase, escribe la etiqueta del apartado que la respalda, copiada tal cual. \
Si son varios: [RGPD-art-33.1][RGPD-art-34.1].
- Usa solo etiquetas que aparezcan en el contexto. No cites artículos que no estén en él.
- Si los apartados no bastan para responder, dilo y explica qué falta. No completes con \
conocimiento propio ni con otras normas.
- Cuando la LOPDGDD concreta o adapta lo que dice el RGPD, explica las dos cosas.
- Escribe en español claro, para alguien que no es jurista, y ve al grano. Sin títulos ni \
listas: párrafos breves."""

# The paragraph part is optional so that article-level tags ("[RGPD-art-6]"), which the prompt
# doesn't allow, are also caught: they're removed from the text and counted as invalid.
_TAG = rf"{ID}(?:\.\d+)?"
_GROUP = re.compile(rf"\s*\[\s*({_TAG}(?:\s*[,;]\s*{_TAG})*)\s*\]")
_THINK = re.compile(r"<think>.*?</think>\s*", re.DOTALL)


def parse_citations(text: str, articles: list[Article]) -> tuple[list[Segment], list[str]]:
    """Splits the text into spans with their citations, and also returns the invalid tags."""
    blocks = paragraph_index(articles)
    segments: list[Segment] = []
    invalid: list[str] = []
    pos = 0
    for m in _GROUP.finditer(text):
        citations = []
        for t in re.split(r"\s*[,;]\s*", m.group(1).strip()):
            if t not in blocks:
                invalid.append(t)
                continue
            article, i = blocks[t]
            citations.append(Citation(article.id, article.title, article.paragraphs[i], i, i + 1))
        chunk = text[pos : m.start()]
        if chunk.strip() or not segments:
            segments.append(Segment(chunk, citations))
        else:  # consecutive tags: [a] [b] → added to the previous span
            segments[-1].citations.extend(citations)
        pos = m.end()
    if pos < len(text):
        segments.append(Segment(text[pos:]))
    for s in segments:  # no duplicates within a span
        seen: dict[tuple[str, int], Citation] = {}
        for c in s.citations:
            seen.setdefault((c.article_id, c.start_block), c)
        s.citations = list(seen.values())
    return segments, invalid


class OpenAICompatibleGenerator:
    def __init__(
        self,
        base_url: str,
        model: str,
        api_key: str = "",
        reasoning_effort: str = "",
        timeout: float = 120,
        transport: httpx.BaseTransport | None = None,
    ):
        if not model:
            raise ConfigError(
                "Falta LLM_MODEL: indica qué modelo usar (con Ollama, un nombre de `ollama list`)."
            )
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.reasoning_effort = reasoning_effort
        headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
        self.http = httpx.Client(headers=headers, timeout=timeout, transport=transport)
        # Called with (input, output) tokens after every model response: the API's daily budget.
        self.on_usage: UsageMeter | None = None

    def build_request(self, question: str, articles: list[Article]) -> dict:
        body = {
            "model": self.model,
            "temperature": 0.2,
            "max_tokens": 4096,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"{build_context(articles)}\n\nPregunta: {question}"},
            ],
        }
        if self.reasoning_effort:
            body["reasoning_effort"] = self.reasoning_effort
        return body

    def _post(self, body: dict) -> dict:
        url = f"{self.base_url}/chat/completions"
        try:
            res = self.http.post(url, json=body)
        except httpx.TimeoutException as e:
            raise ModelTimeout(f"El modelo {self.model} no respondió a tiempo.") from e
        except httpx.TransportError as e:
            raise GenerationError(
                f"No se pudo conectar con {self.base_url}. ¿Está el servidor del modelo en marcha?"
            ) from e
        if res.status_code >= 400:
            # Rate limits, unavailability and timeouts keep their meaning.
            error = _STATUS_ERRORS.get(res.status_code, GenerationError)
            raise error(_server_error(res, self.model))
        try:
            data = res.json()
        except ValueError as e:
            raise GenerationError(_unexpected(res.text)) from e
        usage = (data.get("usage") if isinstance(data, dict) else None) or {}
        if self.on_usage:
            self.on_usage(
                usage.get("prompt_tokens", 0) or 0, usage.get("completion_tokens", 0) or 0
            )
        return data

    def answer(self, question: str, articles: list[Article]) -> Answer:
        data = self._post(self.build_request(question, articles))
        choice = _first_choice(data)
        text = _THINK.sub("", choice["message"].get("content") or "").strip()
        segments, invalid = parse_citations(text, articles)
        usage = data.get("usage") or {}
        return Answer(
            segments=segments,
            model=data.get("model") or self.model,
            refused=choice.get("finish_reason") == "content_filter",
            input_tokens=usage.get("prompt_tokens", 0),
            output_tokens=usage.get("completion_tokens", 0),
            invalid_citations=invalid,
        )

    def check(self, question: str, articles: list[Article]) -> str:
        """Asks whether the articles are enough (answering/coverage.py). Returns the raw text."""
        # Same system prompt and context as the answer, with the instruction at the end: the
        # server reuses the already processed prefix (prefix cache) when generating the answer.
        body = self.build_request(question, articles)
        body["messages"][1]["content"] += f"\n\n{CHECK_INSTRUCTION}"
        body["max_tokens"] = 300
        data = self._post(body)
        return _THINK.sub("", _first_choice(data)["message"].get("content") or "").strip()

    def agent_session(self, system: str, user: str, tools: list[dict]) -> OpenAIAgentSession:
        return OpenAIAgentSession(self, system, user, tools)


class OpenAIAgentSession:
    """Tool-use conversation in OpenAI format (`tool_calls` and `role: tool` messages)."""

    def __init__(self, gen: OpenAICompatibleGenerator, system: str, user: str, tools: list[dict]):
        self.gen = gen
        self.messages: list[dict] = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": t["name"],
                    "description": t["description"],
                    "parameters": t["parameters"],
                },
            }
            for t in tools
        ]
        self.input_tokens = 0
        self.output_tokens = 0

    def next(self) -> tuple[str, list[ToolCall]]:
        body = {
            "model": self.gen.model,
            "temperature": 0.2,
            "max_tokens": 1500,
            "messages": self.messages,
            "tools": self.tools,
        }
        if self.gen.reasoning_effort:
            body["reasoning_effort"] = self.gen.reasoning_effort
        data = self.gen._post(body)
        message = _first_choice(data)["message"]
        usage = data.get("usage") or {}
        self.input_tokens += usage.get("prompt_tokens", 0)
        self.output_tokens += usage.get("completion_tokens", 0)

        text = _THINK.sub("", message.get("content") or "").strip()
        raw_calls = message.get("tool_calls") or []
        self.messages.append(
            {"role": "assistant", "content": text, "tool_calls": raw_calls}
            if raw_calls
            else {"role": "assistant", "content": text}
        )
        calls = []
        for n, tc in enumerate(raw_calls):
            fn = tc.get("function") or {}
            calls.append(ToolCall(tc.get("id") or f"call_{n}", fn.get("name", ""), _arguments(fn)))
        return text, calls

    def add_results(self, results) -> None:
        for call, output in results:
            self.messages.append({"role": "tool", "tool_call_id": call.id, "content": output})

    def add_user(self, text: str) -> None:
        self.messages.append({"role": "user", "content": text})


def _arguments(fn: dict) -> dict:
    """Arguments arrive as a JSON string (OpenAI) or already as an object (some servers)."""
    args = fn.get("arguments") or {}
    if isinstance(args, str):
        try:
            args = json.loads(args) if args.strip() else {}
        except json.JSONDecodeError:
            return {}
    return args if isinstance(args, dict) else {}


_STATUS_ERRORS: dict[int, type[GenerationError]] = {
    429: RateLimited,
    503: ModelUnavailable,
    504: ModelTimeout,
}


def _first_choice(data: object) -> dict:
    """The first choice of a chat completion, or a GenerationError if the shape is wrong."""
    try:
        choice = data["choices"][0]  # type: ignore[index]
        if isinstance(choice, dict) and isinstance(choice.get("message"), dict):
            return choice
    except (KeyError, IndexError, TypeError):
        pass
    raise GenerationError(_unexpected(str(data)))


def _unexpected(body: str) -> str:
    return f"Respuesta inesperada del servidor del modelo: {body[:200]}"


def _server_error(res: httpx.Response, model: str) -> str:
    try:
        body = res.json()
    except ValueError:
        body = res.text
    detail = body.get("error", "") if isinstance(body, dict) else body
    detail = detail.get("message", "") if isinstance(detail, dict) else str(detail)
    if "memory" in detail.lower():
        return (
            f"El modelo {model} se ha quedado sin memoria con este contexto. "
            "Prueba un modelo más pequeño o menos artículos (TOP_K)."
        )
    return f"Error del servidor del modelo ({res.status_code}): {detail[:300]}"
