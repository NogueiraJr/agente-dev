# Governança e segurança

## Segredos

- Nenhuma chave de API é versionada.
- Para OpenAI, defina `OPENAI_API_KEY` no ambiente.
- Para Ollama, não é necessário chave.

## Boas práticas

- O projeto usa variáveis de ambiente para configuração (`.env` opcional).
- A vector store é persistida em `data/chroma`; ajuste `VECTORSTORE_PATH` se necessário.
- As ferramentas são funções puras e testáveis.
- O código segue a estrutura em camadas (config, corpus, embedder, vectorstore, retriever, tools, memory, model, agent, telemetry).
- Documentação em português (README, docs/, specs/).

## Mentoria técnica

Este projeto pode ser usado como material para mentoria técnica sobre:
- RAG com LangChain e Chroma.
- Ferramentas MCP com o SDK Python.
- Orquestração de agentes com LangGraph.
- Observabilidade com OpenTelemetry.
