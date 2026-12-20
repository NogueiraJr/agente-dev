"""Ferramentas (fonte única) que o agente e o MCP server podem usar."""
from __future__ import annotations

from datetime import datetime

_retriever = None


def set_retriever(retriever) -> None:
    """Define o retriever global (usado pelas ferramentas)."""
    global _retriever
    _retriever = retriever


def search_docs(query: str, top_k: int = 3) -> str:
    """Busca os chunks mais relevantes do corpus para a query."""
    if _retriever is None:
        raise RuntimeError("Retriever not initialized")
    chunks = _retriever.search(query, top_k=top_k)
    return "\n\n".join(chunks) if chunks else "Nenhum documento relevante."


def list_documents() -> str:
    """Lista os documentos .md do corpus."""
    from .corpus import load_documents

    docs = load_documents("corpus")
    if not docs:
        return "Nenhum documento no corpus."
    return "\n\n".join([f"--- Documento {i+1} ---\n{d[:200]}" for i, d in enumerate(docs)])


def get_current_date() -> str:
    """Retorna a data atual (YYYY-MM-DD)."""
    return datetime.now().strftime("%Y-%m-%d")
