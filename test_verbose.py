import os
import sys
os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'

sys_path = 'D:/Projects/AIEstudy/agente-dev'
if sys_path not in sys.path:
    sys.path.insert(0, sys_path)

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from agente.agent import build_agent

agent = build_agent()
result = agent.invoke({"messages": [HumanMessage(content="Qual é a política de deploys?")]})
msgs = result.get("messages", [])
print(f"Messages count: {len(msgs)}")
if msgs:
    last = msgs[-1]
    content = getattr(last, "content", None)
    print(f"Content type: {type(content)}")
    if isinstance(content, list):
        parts = []
        for block in content:
            if hasattr(block, "text"):
                parts.append(block.text)
        content = " | ".join(parts)
    print(f"Content: {content}")