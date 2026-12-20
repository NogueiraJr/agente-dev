"""MCP server do projeto.

Expõe as ferramentas (search_docs, list_documents, get_current_date) via MCP.
O cliente (no CLI/agent) conecta-se a este servidor via stdio.
"""
from __future__ import annotations

from mcp.server import FastMCP

# Importa as ferramentas e o setup do retriever
from cli import ensure_retriever
from agente.tools import set_retriever, search_docs, list_documents, get_current_date


def main() -> None:
    # Indexa o corpus e define o retriever global
    retriever = ensure_retriever()
    set_retriever(retriever)

    mcp = FastMCP("Agente")

    # Registra as ferramentas (o MCP lê type hints e docstrings)
    mcp.tool()(search_docs)
    mcp.tool()(list_documents)
    mcp.tool()(get_current_date)

    # Roda o servidor stdio
    mcp.run()


if __name__ == "__main__":
    main()
