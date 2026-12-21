@echo off
:: Define a variável de ambiente necessária para o Ollama funcionar no Windows
set OLLAMA_HOST=http://127.0.0.1:11434

cd /d "D:\Projects\AIEstudy\agente-dev"

:: Ativa o ambiente virtual
call .venv\Scripts\activate

:: Executa o CLI (com suporte a --verbose para ver todo o fluxo)
python cli.py %*