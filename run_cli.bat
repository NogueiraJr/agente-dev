@echo off
set OLLAMA_HOST=http://127.0.0.1:11434
cd /d "D:\Projects\AIEstudy\agente-dev"
call .venv\Scripts\activate
python cli.py %1