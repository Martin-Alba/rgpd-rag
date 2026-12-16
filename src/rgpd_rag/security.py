"""HTTP hardening: body size limit, security headers and input cleaning.

Found with a local attack run against the API (see the README, "Security"):

- Request bodies of any size were read and parsed (5 MB in the test), and validation errors
  echoed the whole input back.
- No security headers, so the page relied only on escaping to stop injected HTML.
- A NUL byte reached PostgreSQL, which rejects it, and the request failed with a 500.

The Host header check (DNS rebinding) uses Starlette's `TrustedHostMiddleware`, set up in
`api.py`.
"""

from __future__ import annotations

import base64
import hashlib
import re
from pathlib import Path

from starlette.datastructures import MutableHeaders
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Message, Receive, Scope, Send

# A question is at most 500 characters; 16 KB leaves room for JSON escaping and extra fields.
MAX_BODY_BYTES = 16 * 1024

# Control characters except tab, newline and carriage return. Used as a validation pattern
# (`ALLOWED_TEXT`) and to clean text that comes from models or MCP clients (`clean_text`).
_CONTROL = r"\x00-\x08\x0B\x0C\x0E-\x1F\x7F"
ALLOWED_TEXT = rf"^[^{_CONTROL}]*$"
_CONTROL_RE = re.compile(f"[{_CONTROL}]")


def clean_text(text: str) -> str:
    """Removes control characters (PostgreSQL rejects NUL in text)."""
    return _CONTROL_RE.sub("", text)


class BodySizeLimit:
    """Rejects requests whose body is larger than `max_bytes` with a 413.

    Checks `Content-Length` first and also counts the bytes actually received, so a chunked
    body without that header can't get around the limit.
    """

    def __init__(self, app: ASGIApp, max_bytes: int = MAX_BODY_BYTES):
        self.app = app
        self.max_bytes = max_bytes

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        length = dict(scope["headers"]).get(b"content-length")
        if length is not None and (not length.isdigit() or int(length) > self.max_bytes):
            await _too_large(scope, receive, send)
            return

        received: list[Message] = []
        size = 0
        while True:
            message = await receive()
            received.append(message)
            if message["type"] != "http.request":
                break
            size += len(message.get("body", b""))
            if size > self.max_bytes:
                await _too_large(scope, receive, send)
                return
            if not message.get("more_body", False):
                break

        async def replay() -> Message:
            return received.pop(0) if received else await receive()

        await self.app(scope, replay, send)


async def _too_large(scope: Scope, receive: Receive, send: Send) -> None:
    response = JSONResponse({"detail": "La petición es demasiado grande."}, status_code=413)
    await response(scope, receive, send)


def page_csp(html: str) -> str:
    """Content-Security-Policy for the page: only its own inline script and style, by hash.

    The hashes are computed from the file when the app starts, so editing `index.html` doesn't
    break the policy. Anything injected into the page (a `<script>`, an `onerror=`, a
    `javascript:` link) is blocked by the browser even if escaping failed.
    """

    def hashes(tag: str) -> str:
        blocks = re.findall(rf"<{tag}>(.*?)</{tag}>", html, re.S)
        return " ".join(
            "'sha256-" + base64.b64encode(hashlib.sha256(b.encode()).digest()).decode() + "'"
            for b in blocks
        )

    return "; ".join(
        [
            "default-src 'none'",
            f"script-src {hashes('script')}",
            f"style-src {hashes('style')}",
            "connect-src 'self'",
            "img-src 'self'",
            "base-uri 'none'",
            "form-action 'self'",
            "frame-ancestors 'none'",
        ]
    )


class SecurityHeaders:
    """Adds security headers to every response, and the CSP to the page.

    The CSP only goes on the page (`/`): `/docs` loads Swagger UI from a CDN.
    """

    HEADERS = {
        "x-content-type-options": "nosniff",
        "x-frame-options": "DENY",
        "referrer-policy": "no-referrer",
    }

    def __init__(self, app: ASGIApp, page: Path):
        self.app = app
        self.csp = page_csp(page.read_text(encoding="utf-8"))

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        started = False

        async def send_with_headers(message: Message) -> None:
            nonlocal started
            if message["type"] == "http.response.start":
                started = True
                headers = MutableHeaders(scope=message)
                for name, value in self.HEADERS.items():
                    headers[name] = value
                if scope["path"] == "/":
                    headers["content-security-policy"] = self.csp
            await send(message)

        try:
            await self.app(scope, receive, send_with_headers)
        except Exception:
            # An unhandled error would otherwise get Starlette's bare 500, built outside this
            # middleware and without these headers. Answer here and re-raise so the server
            # still logs the traceback.
            if not started:
                response = JSONResponse({"detail": "Error interno del servidor."}, 500)
                await response(scope, receive, send_with_headers)
            raise
