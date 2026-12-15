"""Generación con cualquier servidor compatible con la API de OpenAI (`/v1/chat/completions`).

Sirve para modelos locales (Ollama, LM Studio, llama.cpp, mlx-lm) y para APIs en la nube con
el mismo formato (Groq, OpenRouter…).

Estos modelos no tienen citas nativas como Claude. Cada apartado se envía con una etiqueta
(`[RGPD-art-33.1]`), se pide al modelo que la copie detrás de cada frase y, al recibir la
respuesta, se comprueba que cada etiqueta existe en el contexto enviado. Las que no existen se
descartan y se cuentan en `Answer.invalid_citations`: la garantía que con Claude da la API,
aquí la da este código.
"""

from __future__ import annotations

import json
import re

import httpx

from .context import build_context, tag
from .generation import Answer, Citation, GenerationError, Segment
from .sources import Article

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

_TAG = r"(?:RGPD|LOPDGDD)-[A-Za-z0-9-]+\.\d+"
_GROUP = re.compile(rf"\s*\[\s*({_TAG}(?:\s*[,;]\s*{_TAG})*)\s*\]")
_THINK = re.compile(r"<think>.*?</think>\s*", re.DOTALL)


def parse_citations(text: str, articles: list[Article]) -> tuple[list[Segment], list[str]]:
    """Separa el texto en tramos con sus citas y devuelve también las etiquetas inválidas."""
    blocks: dict[str, tuple[Article, int]] = {
        tag(a, i): (a, i) for a in articles for i in range(len(a.paragraphs))
    }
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
        else:  # etiquetas seguidas: [a] [b] → se suman al tramo anterior
            segments[-1].citations.extend(citations)
        pos = m.end()
    if pos < len(text):
        segments.append(Segment(text[pos:]))
    for s in segments:  # sin duplicados dentro de un tramo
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
        timeout: float = 600,
        transport: httpx.BaseTransport | None = None,
    ):
        if not model:
            raise GenerationError(
                "Falta LLM_MODEL: indica qué modelo usar (con Ollama, un nombre de `ollama list`).",
                503,
            )
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.reasoning_effort = reasoning_effort
        headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
        self.http = httpx.Client(headers=headers, timeout=timeout, transport=transport)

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
            raise GenerationError(f"El modelo {self.model} no respondió a tiempo.", 504) from e
        except httpx.TransportError as e:
            raise GenerationError(
                f"No se pudo conectar con {self.base_url}. ¿Está el servidor del modelo en marcha?"
            ) from e
        if res.status_code >= 400:
            raise GenerationError(_server_error(res, self.model))
        return res.json()

    def answer(self, question: str, articles: list[Article]) -> Answer:
        data = self._post(self.build_request(question, articles))
        choice = data["choices"][0]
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
        """Pregunta si los artículos bastan (ver coverage.py). Devuelve el texto tal cual."""
        from .coverage import CHECK_INSTRUCTION

        # Mismo sistema y mismo contexto que la respuesta, con la instrucción al final: el
        # servidor reutiliza el prefijo ya procesado (caché de prefijo) al generar la respuesta.
        body = self.build_request(question, articles)
        body["messages"][1]["content"] += f"\n\n{CHECK_INSTRUCTION}"
        body["max_tokens"] = 300
        data = self._post(body)
        return _THINK.sub("", data["choices"][0]["message"].get("content") or "").strip()

    def agent_session(self, system: str, user: str, tools: list[dict]) -> OpenAIAgentSession:
        return OpenAIAgentSession(self, system, user, tools)


class OpenAIAgentSession:
    """Conversación con herramientas en formato OpenAI (`tool_calls` y mensajes `role: tool`)."""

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

    def next(self):
        from .agent import ToolCall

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
        usage = data.get("usage") or {}
        self.input_tokens += usage.get("prompt_tokens", 0)
        self.output_tokens += usage.get("completion_tokens", 0)

        message = data["choices"][0]["message"]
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
    """Los argumentos llegan como JSON en texto (OpenAI) o ya como objeto (algunos servidores)."""
    args = fn.get("arguments") or {}
    if isinstance(args, str):
        try:
            args = json.loads(args) if args.strip() else {}
        except json.JSONDecodeError:
            return {}
    return args if isinstance(args, dict) else {}


def _server_error(res: httpx.Response, model: str) -> str:
    try:
        detail = res.json().get("error", "")
        detail = detail.get("message", "") if isinstance(detail, dict) else str(detail)
    except ValueError:
        detail = res.text
    if "memory" in detail.lower():
        return (
            f"El modelo {model} se ha quedado sin memoria con este contexto. "
            "Prueba un modelo más pequeño o menos artículos (TOP_K)."
        )
    return f"Error del servidor del modelo ({res.status_code}): {detail[:300]}"
