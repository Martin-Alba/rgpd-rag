"""The MCP server with a real MCP client, in the same process and without a database."""

import anyio
from mcp import Client

from rgpd_rag.mcp_server import build_server

from .test_agent import FakeLibrary


def run(coro_fn):
    return anyio.run(coro_fn)


def test_tools_are_listed_as_read_only():
    async def main():
        async with Client(build_server(FakeLibrary)) as client:
            return (await client.list_tools()).tools

    tools = {t.name: t for t in run(main)}
    assert set(tools) == {"buscar", "leer"}
    assert all(t.annotations.read_only_hint for t in tools.values())
    assert "términos jurídicos" in tools["buscar"].description


def test_search_and_read_through_mcp():
    library = FakeLibrary()

    async def main():
        async with Client(build_server(lambda: library)) as client:
            found = await client.call_tool("buscar", {"consulta": "licitud del tratamiento"})
            read = await client.call_tool("leer", {"ids": ["RGPD art. 6", "RGPD-art-99"]})
            return found.content[0].text, read.content[0].text

    found, read = run(main)
    assert "- RGPD-art-6: RGPD · RGPD-art-6" in found
    assert "[RGPD-art-6.1] 1. Licitud" in read
    assert "No encontrados: RGPD-art-99" in read
    assert library.searches == ["licitud del tratamiento"]
