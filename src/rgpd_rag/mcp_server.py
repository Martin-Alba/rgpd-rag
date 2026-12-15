"""Servidor MCP: el RGPD y la LOPDGDD como herramientas para cualquier cliente MCP.

Expone `buscar` y `leer`, las mismas herramientas que usa el agente (`library.py`). No expone
«preguntar»: quien llama ya es un modelo y le basta con buscar y leer el texto oficial.

    rgpd-rag mcp                         # stdio
    claude mcp add rgpd -- uv --directory /ruta/a/rgpd-rag run rgpd-rag mcp

La conexión a PostgreSQL y el modelo de embeddings se cargan en la primera llamada, para que el
servidor arranque al instante. Nada se escribe en stdout: es el canal del protocolo.
"""

from __future__ import annotations

from collections.abc import Callable

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from .library import Library, format_read, format_search

INSTRUCTIONS = """\
Texto oficial del RGPD (Reglamento (UE) 2016/679) y de la LOPDGDD (Ley Orgánica 3/2018, \
consolidada), publicado por el BOE.

1. `buscar` con términos jurídicos devuelve ids y títulos.
2. `leer` devuelve el texto con una etiqueta por apartado, por ejemplo [RGPD-art-6.1].

Cita por etiqueta. Los considerandos (RGPD-cons-N) explican la norma, pero no son la regla."""

READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False, idempotent_hint=True)
MAX_RESULTS = 15
MAX_READ = 6


def build_server(get_library: Callable[[], Library]) -> MCPServer:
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


def _default_library() -> Callable[[], Library]:
    """Abre la conexión y carga el modelo la primera vez que se usa una herramienta."""
    state: dict[str, Library] = {}

    def get() -> Library:
        if "library" not in state:
            import psycopg
            from pgvector.psycopg import register_vector

            from . import db
            from .config import get_settings
            from .embeddings import Embedder
            from .retrieval import Retriever

            settings = get_settings()
            conn = psycopg.connect(settings.database_url, autocommit=True)
            register_vector(conn)
            if db.indexed_model(conn) is None:
                raise RuntimeError("La base de datos está vacía. Ejecuta antes: rgpd-rag index")
            retriever = Retriever(conn, Embedder(settings.embedding_model))
            state["library"] = Library(retriever, settings.retrieval_mode)
        return state["library"]

    return get


def main() -> None:
    build_server(_default_library()).run("stdio")
