import os
import sys

sys.path.insert(0, 'D:/Projects/AIEstudy/agente-dev')
os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'

from agente.agent import build_agent
from langchain_core.messages import HumanMessage

agent = build_agent()
inputs = {'messages': [HumanMessage(content='Qual é a política de deploys?')]}

# Apenas o stream, sem o verbose wrapping
count = 0
print("=== STREAM TEST ===")
for step_info in agent.stream(inputs, {'recursion_limit': 10}):
    count += 1
    print(f'Step {count}:')
    if isinstance(step_info, dict):
        model_data = step_info.get('model', {})
        if model_data:
            messages = model_data.get('messages', [])
            if messages:
                for msg in messages:
                    if hasattr(msg, 'content') and msg.content:
                        content = str(msg.content)
                        if content.startswith('{'):
                            print(f'  JSON: {content}')
                        else:
                            print(f'  Text: {content[:200]}')
print(f'Total steps: {count}')