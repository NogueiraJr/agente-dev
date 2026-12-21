import os
import sys

sys.path.insert(0, 'D:/Projects/AIEstudy/agente-dev')

# Set OLLAMA_HOST explicitly
os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'

from agente.config import get_settings
s = get_settings()
print(f"OLLAMA_HOST from config: {s.ollama_host}")
print(f"Environment OLLAMA_HOST: {os.environ.get('OLLAMA_HOST')}")