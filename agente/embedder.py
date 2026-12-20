"""Factory de embedders (Ollama ou OpenAI)."""
from __future__ import annotations

from langchain_core.embeddings import Embeddings
from langchain_ollama import OllamaEmbeddings
from langchain_openai import OpenAIEmbeddings


def get_embeddings() -> Embeddings:
    """Retorna o embedder conforme o provedor de LLM configurado.

    Returns:
        Objeto que implementa a interface langchain_core.embeddings.Embeddings.
    """
    from .config import get_settings

    s = get_settings()
    if s.llm_provider == "openai":
        return OpenAIEmbeddings(model=s.embedding_model)
    else:
        return OllamaEmbeddings(model=s.embedding_model, base_url=s.ollama_host)
