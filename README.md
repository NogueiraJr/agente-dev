# Agente de Suporte ao Ciclo de Desenvolvimento

Projeto Python que implementa um agente de IA Generativa voltado ao ciclo de
desenvolvimento de software. O agente usa **RAG** sobre um corpus de documentos,
**ferramentas MCP**, **orquestração com LangGraph** (via `create_agent` do
LangChain), **Chroma** como base vetorial, **LangChain** para integração com
Ollama/OpenAI, **Semantic Kernel** (adapter de exemplo) e **OpenTelemetry**
para observabilidade.

## Stack principal

- Python (>= 3.11)
- LLMs (Ollama local ou OpenAI)
- RAG
- Bases vetoriais (Chroma)
- MCP

## Diferenciais

- LangGraph
- LangChain
- Semantic Kernel
- GitHub
- Copilot
- OpenTelemetry

## Pré-requisitos

- Python 3.11+
- Ollama rodando (local) — ou acesso à API OpenAI
- Modelos baixados:
  - `ollama pull qwen2.5-coder:3b` (chat)
  - `ollama pull all-minilm` (embeddings)
- As demais dependências Python (veja `requirements.txt`)

Se o projeto rodar no Windows e o Ollama estiver no WSL, configure:

```powershell
$env:OLLAMA_HOST = "http://172.31.220.71:11434"
```

## Como executar

```powershell
pip install -r requirements.txt
python cli.py "Qual é a política de deploys?"
```

O agente indexa o corpus na primeira execução e depois persiste a base vetorial em `data/chroma`.

## Estrutura do projeto

- `agente/` — pacote com configuração, corpus, embedder, vector store (Chroma),
  retriever, ferramentas, memória, modelo (LangChain/Ollama/OpenAI), agente
  (LangGraph), telemetria e exemplo de Semantic Kernel.
- `corpus/` — documentos Markdown de exemplo.
- `specs/` — especificações SDD (`.sdd`).
- `docs/` — documentação de arquitetura e governança.
- `.github/` — Copilot instructions e CI.

## Ferramentas disponíveis

- `search_docs(query, top_k=3)` — busca os chunks mais relevantes do corpus.
- `list_documents()` — lista os documentos .md do corpus.
- `get_current_date()` — retorna a data atual.

## MCP

O servidor MCP (`mcp_server.py`) expõe as mesmas ferramentas via MCP.
O cliente (na CLI) conecta-se a ele via stdio.

## Observabilidade

OpenTelemetry está configurado para exportar spans no console.
