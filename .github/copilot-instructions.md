# Instruções para o GitHub Copilot

- O projeto é Python 3.11+, com pacote `agente` em `agente/`.
- Use as especificações SDD em `specs/*.sdd` como fonte de verdade para o comportamento.
- Documentação em português (README.md, docs/, specs/).
- Ao adicionar uma funcionalidade, escreva uma spec `.sdd` correspondente antes de implementar.
- O CLI é `python cli.py "pergunta"`.
- O servidor MCP é `python mcp_server.py` (conectado via stdio pelo cliente).
