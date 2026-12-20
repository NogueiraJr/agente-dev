"""Constrói o agente LangGraph (create_agent do LangChain)."""
from __future__ import annotations

from langchain.agents import create_agent

from .config import get_settings
from .model import get_llm
from .tools import search_docs, list_documents, get_current_date


def build_agent():
    """Cria o agente com as ferramentas disponíveis.

    Returns:
        CompiledStateGraph pronto para invocação.
    """
    llm = get_llm()
    tools = [search_docs, list_documents, get_current_date]
    system_prompt = (
        "Você é um assistente que responde com base no corpus e pode usar as ferramentas "
        "disponíveis (search_docs, list_documents, get_current_date)."
    )
    return create_agent(model=llm, tools=tools, system_prompt=system_prompt)
