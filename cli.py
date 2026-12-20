"""CLI do agente.

Uso:
    python cli.py "Qual é a política de deploys?"
    python cli.py --question "Qual é a política de deploys?"
"""
from __future__ import annotations

import argparse

from agente.agent import build_agent
from agente.config import get_settings
from agente.corpus import load_documents, split_chunks
from agente.embedder import get_embeddings
from agente.retriever import Retriever
from agente.tools import set_retriever


def ensure_retriever():
    """Carrega o corpus, indexa na Chroma e retorna um Retriever."""
    from agente.vectorstore import VectorStore

    s = get_settings()
    docs = load_documents(s.corpus_dir)
    chunks = []
    metadatas = []
    for i, d in enumerate(docs):
        for j, c in enumerate(split_chunks(d)):
            chunks.append(c)
            metadatas.append({"source": f"doc_{i}", "chunk": j})

    embeddings = get_embeddings()
    vs = VectorStore(s.vectorstore_path, embeddings)
    if vs.collection.count() == 0:
        vs.add_texts(chunks, metadatas)

    return Retriever(vs, s.top_k)


def main() -> None:
    parser = argparse.ArgumentParser(description="Agente de suporte ao ciclo de desenvolvimento")
    parser.add_argument("question", nargs="?", help="Pergunta do usuário")
    args = parser.parse_args()

    question = args.question or input("Pergunta: ")

    # Indexa o corpus (se necessário) e define o retriever global das ferramentas
    retriever = ensure_retriever()
    set_retriever(retriever)

    # Configura telemetria (OpenTelemetry -> console)
    from agente.telemetry import setup_telemetry

    setup_telemetry()

    # Constrói o agente (LangGraph + LangChain + ferramentas)
    agent = build_agent()

    from langchain_core.messages import HumanMessage

    inputs = {"messages": [HumanMessage(content=question)]}
    result = agent.invoke(inputs)

    # Extrai a última mensagem AI
    messages = result.get("messages", []) if isinstance(result, dict) else result
    last = messages[-1] if messages else None
    if last is not None:
        content = getattr(last, "content", None)
        if isinstance(content, list):
            # junta blocos de conteúdo (texto)
            parts = []
            for block in content:
                if hasattr(block, "text"):
                    parts.append(block.text)
            content = "\n".join(parts)
        print(content if content is not None else "")


if __name__ == "__main__":
    main()
