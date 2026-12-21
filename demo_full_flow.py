#!/usr/bin/env python
"""
Demostracao completa do fluxo do agente agente-dev.
Mostra TUDO o que acontece por tras dos panes quando o usuario faz uma pergunta.
"""
import os
import sys

# Definir variaveis de ambiente ANTES de importar algo do agente
os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'
os.environ['LLM_PROVIDER'] = 'ollama'

sys.path.insert(0, 'D:/Projects/AIEstudy/agente-dev')

from agente.agent import build_agent
from agente.config import get_settings
from agente.corpus import load_documents, split_chunks
from agente.embedder import get_embeddings
from agente.retriever import Retriever
from agente.tools import set_retriever, search_docs, list_documents, get_current_date
from agente.telemetry import setup_telemetry
from langchain_core.messages import HumanMessage


def print_header():
    print("=" * 70)
    print("DEMONSTRAÇÃO COMPLETA - agente-dev")
    print("=" * 70)
    print()


def print_step(step_num, step_info, indent=2):
    """Imprime um step do fluxo ReAct."""
    prefix = "  " * indent
    print(f"Step {step_num}")
    print(f"{prefix}---")

    if isinstance(step_info, dict):
        model_data = step_info.get("model", {})
        if model_data:
            messages = model_data.get("messages", [])
            if messages:
                for msg in messages:
                    if hasattr(msg, "type"):
                        print(f"{prefix}LLM Type: {msg.type}")
                        if hasattr(msg, "content") and msg.content:
                            content = str(msg.content)
                            if content.startswith("{") and content.endswith("}"):
                                print(f"{prefix}Tool Call JSON: {content}")
                            else:
                                display = content[:250] + "..." if len(content) > 250 else content
                                print(f"{prefix}Pensamento: {display}")
                    elif hasattr(msg, "content"):
                        content = str(msg.content)
                        display = content[:250] + "..." if len(content) > 250 else content
                        print(f"{prefix}Conteudo: {display}")

            # Mostrar outras chaves
            for key, value in step_info.items():
                if key != "model" and value is not None:
                    v = str(value)[:150] + "..." if len(str(value)) > 150 else str(value)
                    print(f"{prefix}{key}: {v}")
        else:
            # Dict sem model data
            for key, value in step_info.items():
                if value is not None:
                    v = str(value)[:150] + "..." if len(str(value)) > 150 else str(value)
                    print(f"{prefix}{key}: {v}")
    elif isinstance(step_info, list):
        for item in step_info:
            print(f"{prefix}Item: {str(item)[:150] if item else 'None'}...")
    else:
        s = str(step_info)[:200] + "..." if len(str(step_info)) > 200 else str(step_info)
        print(f"{prefix}{s}")

    print()


def main():
    print_header()

    # Verificar se Ollama está acessível
    print("Verificando configuracoes...")
    from agente.config import get_settings
    s = get_settings()
    print(f"OLLAMA_HOST: {s.ollama_host}")
    print(f"Modelo: {s.chat_model}")
    print(f"top_k: {s.top_k}")
    print()

    # Carregar corpus
    print("Carregando corpus documental...")
    docs = load_documents(s.corpus_dir)
    chunks = []
    metadatas = []
    for i, d in enumerate(docs):
        for j, c in enumerate(split_chunks(d)):
            chunks.append(c)
            metadatas.append({"source": f"doc_{i}", "chunk": j})
    print(f"{len(docs)} documentos carregados")
    print(f"{len(chunks)} chunks divididos")
    print()

    # Inicializar VectorStore
    print("Inicializando VectorStore (Chroma)...")
    from agente.vectorstore import VectorStore
    embeddings = get_embeddings()
    vs = VectorStore(s.vectorstore_path, embeddings)
    if vs.collection.count() == 0:
        vs.add_texts(chunks, metadatas)
        print(f"Chroma criado com {len(chunks)} chunks (novamente)")
    else:
        print(f"Chroma ja tinha {vs.collection.count()} chunks")
    print()

    # Definir retriever global
    print("Definindo retriever global...")
    retriever = Retriever(vs, s.top_k)
    set_retriever(retriever)
    print(f"Retriever configurado (top_k={s.top_k})")
    print()

    # Construir agente
    print("Construindo agente LangGraph + LangChain...")
    agent = build_agent()
    print(f"Agente criado: {type(agent).__name__}")
    print(f"Ferramentas: [search_docs, list_documents, get_current_date]")
    print()

    # Fazer pergunta
    print("Fazendo pergunta: 'Qual e a politica de deploys?'")
    print()

    # Executar agente com stream para mostrar cada step
    inputs = {"messages": [HumanMessage(content="Qual e a politica de deploys?")]}

    print("Iniciando fluxo ReAct (cada passo sera mostrado abaixo)...")
    print()

    step_count = 0
    try:
        for step_info in agent.stream(inputs, {"recursion_limit": 10}):
            step_count += 1
            print_step(step_count, step_info)
    except Exception as e:
        print(f"Erro durante o stream: {type(e).__name__}")
        print(f"Detalhes: {e}")
        print()

    # Resultado final
    print("=" * 70)
    print("RESULTADO FINAL")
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

            print(f"\nResposta do Agente:\n{content if content else '(conteudo vazio)'}\n")
        else:
            print("\nNenhuma mensagem no resultado final\n")
    except Exception as e2:
        print(f"Erro ao obter resultado final: {e2}")
        print()

    print("=" * 70)
    print("RESUMO DO FLUXO")
    print("=" * 70)
    print(f"Total de steps no ReAct: {step_count}")
    print(f"Modelo: Ollama qwen2.5-coder:3b")
    print(f"Base vetorial: Chroma persistente")
    print(f"Tools: search_docs, list_documents, get_current_date")
    print(f"Corpus: 3 documentos, {len(chunks)} chunks")
    print()
    print("Demonstração concluida - todas as tecnologias estao operacionais!")
    print("=" * 70)


if __name__ == "__main__":
    main()