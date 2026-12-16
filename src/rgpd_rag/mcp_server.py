"""MCP server: the GDPR (RGPD) and the LOPDGDD as tools for any MCP client.

Exposes `buscar` (search) and `leer` (read), the same tools the agent uses (`search/library.py`). It
doesn't expose "ask": the caller is already a model, and searching and reading the official
text is all it needs. Tool names, descriptions and output stay in Spanish, like the corpus.

    rgpd-rag mcp                         # stdio
    claude mcp add rgpd -- uv --directory /path/to/rgpd-rag run rgpd-rag mcp

The PostgreSQL connection and the embedding model load on the first call, so the server
starts instantly. Nothing is written to stdout: it is the protocol channel.
"""

from __future__ import annotations

from collections.abc import Callable

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from rgpd_rag.search.library import ArticleSource, format_read, format_search

INSTRUCTIONS = """\
Texto oficial del RGPD (Reglamento (UE) 2016/679) y de la LOPDGDD (Ley Orgánica 3/2018, \
consolidada), publicado por el BOE.

1. `buscar` con términos jurídicos devuelve ids y títulos.
2. `leer` devuelve el texto con una etiqueta por apartado, por ejemplo [RGPD-art-6.1].

Cita por etiqueta. Los considerandos (RGPD-cons-N) explican la norma, pero no son la regla."""

READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False, idempotent_hint=True)
MAX_RESULTS = 15
MAX_READ = 6


def build_server(get_library: Callable[[], ArticleSource]) -> MCPServer:
    server = MCPServer(
        name="rgpd-rag", title="RGPD y LOPDGDD", instructions=INSTRUCTIONS, log_level="WARNING"
    )

    @server.tool(annotations=READ_ONLY, structured_output=False)
    def buscar(consulta: str, k: int = 8) -> str:
        """Busca por significado en el RGPD y la LOPDGDD. Devuelve ids y títulos, no el texto.

        Funciona mejor con términos jurídicos («licitud del tratamiento», «violación de la
        seguridad») que con lenguaje coloquial. Si la consulta cita un artículo («artículo 9
        del RGPD»), ese artículo sale primero.
        """
        return format_search(get_library().search(consulta, max(1, min(k, MAX_RESULTS))))

    @server.tool(annotations=READ_ONLY, structured_output=False)
    def leer(ids: list[str]) -> str:
        """Devuelve el texto oficial completo de hasta 6 artículos, considerandos o disposiciones.

        Acepta ids de `buscar` (RGPD-art-6, RGPD-cons-46, LOPDGDD-art-7, LOPDGDD-da-17) o
        formas como «artículo 6 RGPD». Cada apartado lleva una etiqueta para citarlo.
        """
        articles, missing = get_library().read(ids[:MAX_READ])
        return format_read(articles, missing, with_urls=True)

    return server


def _default_library() -> Callable[[], ArticleSource]:
    """Opens the database pool and loads the model the first time a tool is used.

    So the server starts instantly. The pool replaces connections that broke (for instance,
    after a PostgreSQL restart), so the server doesn't need restarting.
    """
    state: dict[str, ArticleSource] = {}

    def get() -> ArticleSource:
        if "library" not in state:
            from rgpd_rag.config import get_settings
            from rgpd_rag.services import open_services

            state["library"] = open_services(get_settings()).library()
        return state["library"]

    return get


def main() -> None:
    build_server(_default_library()).run("stdio")
