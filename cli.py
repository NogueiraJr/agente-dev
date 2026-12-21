"""CLI do agente.

Uso:
    python cli.py "Qual é a política de deploys?"
    python cli.py --question "Qual é a política de deploys?"

Modo verbose (mostra TUDO o que acontece por trás dos panes - fluxo ReAct completo):
    python cli.py --verbose "Qual é a política de deploys?"
    
Usando o bat:
    .\run_cli.bat --verbose "Qual é a política de deploys?"
"""
from __future__ import annotations

import argparse
import os
import sys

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
    parser.add_argument("--verbose", action="store_true", help="Mostra tudo o que acontece por trás dos panes (fluxo ReAt completo com cada step, thought, action e observation)")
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

    # Modo verbose: mostra cada step do fluxo ReAct
    if args.verbose:
        print("=" * 70)
        print("🔍 MODO VERBOSE - Tudo o que acontece por trás dos panes")
        print("=" * 70)
        print(f"\n📝 Pergunta: '{question}'\n")

        step_count = 0
        # Usa stream() em vez de invoke() para ver cada step do ReAct
        try:
            for step_info in agent.stream(inputs, {"recursion_limit": 10}):
                step_count += 1
                print(f"▶️  Step {step_count}")
                print("-" * 50)

                # O stream yielded dicas do tipo {'model': {'messages': [...]}}
                if isinstance(step_info, dict):
                    model_data = step_info.get("model", {})
                    if model_data:
                        messages = model_data.get("messages", [])
                        if messages:
                            for msg in messages:
                                if hasattr(msg, "type"):
                                    print(f"   🤖 LLM Type: {msg.type}")
                                    if hasattr(msg, "content") and msg.content:
                                        content = str(msg.content)
                                        # O conteúdo pode ser JSON da tool call
                                        if content.startswith("{") and content.endswith("}"):
                                            print(f"   📋 Tool Call JSON: {content}")
                                        else:
                                            # Texto pensante do LLM
                                            if len(content) > 200:
                                                content = content[:200] + "..."
                                            print(f"   💭 Pensamento: {content}")
                                elif hasattr(msg, "content"):
                                    content = str(msg.content)
                                    if len(content) > 200:
                                        content = content[:200] + "..."
                                    print(f"   📄 Conteúdo: {content}")

                    # Mostrar outras informações do step
                    for key, value in step_info.items():
                        if key != "model" and value is not None:
                            v = str(value)
                            if len(v) > 150:
                                v = v[:150] + "..."
                            print(f"   ℹ️  {key}: {v}")
                elif isinstance(step_info, list):
                    for item in step_info:
                        print(f"   📦 Item: {str(item)[:150] if item else 'None'}...")
                else:
                    s = str(step_info)
                    if len(s) > 200:
                        s = s[:200] + "..."
                    print(f"   ℹ️  {s}")

                print()

        except Exception as e:
            print(f"\n⚠ Erro durante o stream: {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            print("Continuando para o resultado final...")

        # Após o stream, obtém o resultado final com invoke
        print("=" * 70)
        print("� RESULTADO FINAL")
        print("=" * 70)
        try:
            result = agent.invoke(inputs)
            messages = result.get("messages", []) if isinstance(result, dict) else result
            last = messages[-1] if messages else None
            if last is not None:
                content = getattr(last, "content", None)
                if isinstance(content, list):
                    parts = []
                    for block in content:
                        if hasattr(block, "text"):
                            parts.append(block.text)
                    content = "\n".join(parts)
                print(f"\n✅ Resposta do Agente:\n{content if content else '(vazio)'}\n")
            else:
                print("\n⚠ Nenhuma mensagem no resultado final")
        except Exception as e2:
            print(f"\n❌ Erro ao obter resultado final: {e2}")

        print("=" * 70 + "\n")
    else:
        # Modo normal: apenas o resultado final (compatível com o anterior)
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
        else:
            print("Nenhuma mensagem encontrada")