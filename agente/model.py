"""Factory de LLMs via LangChain (Ollama ou OpenAI)."""
from __future__ import annotations

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI


def get_llm() -> BaseChatModel:
    """Retorna o chat model configurado.

    Returns:
        Instância de BaseChatModel (ChatOllama ou ChatOpenAI).
    """
    from .config import get_settings

    s = get_settings()
    if s.llm_provider == "openai":
        import os
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY não definido")
        return ChatOpenAI(model=s.chat_model, api_key=api_key)
    else:
        return ChatOllama(model=s.chat_model, base_url=s.ollama_host)
