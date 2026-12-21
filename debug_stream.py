import os
import sys

os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'

sys_path = 'D:/Projects/AIEstudy/agente-dev'
if sys_path not in sys.path:
    sys.path.insert(0, sys_path)

from agente.agent import build_agent
from langchain_core.messages import HumanMessage

agent = build_agent()
inputs = {'messages': [HumanMessage(content='Qual é a política de deploys?')]}

# Test stream
count = 0
print("=== TESTE DO STREAM ===")
for step_info in agent.stream(inputs, {'recursion_limit': 10}):
    count += 1
    print(f'Step {count}:')
    print(f'  Type: {type(step_info).__name__}')
    print(f'  Repr: {repr(step_info)[:300]}')
    print()

print(f'Total steps: {count}')