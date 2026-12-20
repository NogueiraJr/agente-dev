# Arquitetura

## Visão geral

O projeto é uma aplicação CLI (`cli.py`) que executa um agente de IA.
O agente é construído com LangGraph (via `create_agent` do LangChain) e possui
as ferramentas `search_docs`, `list_documents` e `get_current_date`.

O RAG é implementado assim:

1. Os documentos `.md` do diretório `corpus/` são carregados.
2. Cada documento é dividido em chunks (por parágrafos).
3. Os chunks são embutidos (via Ollama ou OpenAI, conforme `LLM_PROVIDER`).
4. Os embeddings são armazenados na base vetorial Chroma (persistente em `data/chroma`).
5. A query do usuário é usada para recuperar os chunks mais relevantes (top_k).
6. O agente (ReAct) pode chamar a ferramenta `search_docs` para obter os chunks
   relevantes e usá-los para responder.

## Componentes

- `agente/config.py` — configurações via variáveis de ambiente.
- `agente/corpus.py` — carregamento e split dos documentos.
- `agente/embedder.py` — factory de embedders (Ollama ou OpenAI).
- `agente/vectorstore.py` — vector store Chroma.
- `agente/retriever.py` — busca por similaridade.
- `agente/tools.py` — ferramentas (fonte única).
- `agente/memory.py` — memória de conversa (janela limitada).
- `agente/model.py` — factory de LLM (LangChain: ChatOllama/ChatOpenAI).
- `agente/model_semantic_kernel.py` — exemplo de uso do Semantic Kernel.
- `agente/agent.py` — construção do agente LangGraph.
- `agente/telemetry.py` — configuração do OpenTelemetry.

## Fluxo do CLI

1. `ensure_retriever()` carrega o corpus, cria a vector store (Chroma) e retorna um `Retriever`.
2. O retriever é injetado nas ferramentas (`set_retriever`).
3. O agente é construído com `create_agent` (LangGraph) usando o LLM configurado e as ferramentas.
4. A pergunta do usuário é enviada ao agente.
5. O agente pode chamar as ferramentas (incluindo `search_docs`) e gerar a resposta.
6. A última mensagem AI é impressa.

## MCP

O script `mcp_server.py` cria um servidor MCP que expõe as mesmas ferramentas.
O cliente (dentro do CLI/agent) conecta-se a ele via stdio.

## Observabilidade

O OpenTelemetry está configurado para exportar spans no console
(`ConsoleSpanExporter`). Os spans são gerados pelos componentes (por exemplo,
pelo embedder e pelo LLM).

## Semantic Kernel

O módulo `agente/model_semantic_kernel.py` demonstra como usar o
Semantic Kernel Python com o endpoint OpenAI-compatible do Ollama.
