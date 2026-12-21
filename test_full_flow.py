import os
os.environ['OLLAMA_HOST'] = 'http://127.0.0.1:11434'

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from agente.agent import build_agent
from agente.config import get_settings
from agente.tools import set_retriever, search_docs, list_documents, get_current_date
from agente.telemetry import setup_telemetry

setup_telemetry()
s = get_settings()

print("=" * 60)
print("CONSTRUINDO AGENTE...")
print("=" * 60)

agent = build_agent()
print("\n" + "=" * 60)
print("EXECUTANDO: 'Qual e a politica de deploys?'")
print("=" * 60 + "\n")

# Usar stream() para ver cada passo do ReAct
print("--- Iniciando stream() ---\n")

step_count = 0
for step_info in agent.stream(
    {"messages": [HumanMessage(content="Qual e a politica de deploys?")]},
    {"recursion_limit": 10}
):
    step_count += 1
    print(f"Step {step_count}:")
    print(f"  Type: {type(step_info).__name__}")
    
    # O stream yield dicas do tipo {'messages': [...]} ou o resultado final
    if isinstance(step_info, dict):
        if 'messages' in step_info and step_info['messages']:
            for msg in step_info['messages']:
                if hasattr(msg, 'content') and msg.content:
                    content = str(msg.content)
                    print(f"  Mensagem: {content[:150]}...")
        # Se não tiver messages, imprimir as chaves do dict
        else:
            print(f"  Chaves: {list(step_info.keys())}")
            for k, v in step_info.items():
                if v is not None:
                    print(f"    {k}: {str(v)[:100]}...")
    elif isinstance(step_info, list):
        for item in step_info:
            print(f"  Item: {str(item)[:100] if item else 'None'}...")
    else:
        print(f"  Outro: {str(step_info)[:200]}")
    
    print("-" * 50 + "\n")

print("=" * 60)
print(f"--- Etapa final ({step_count} steps) ---")
print("=" * 60 + "\n")

# Agora pegar o resultado final com invoke
result = agent.invoke({
    "messages": [HumanMessage(content="Qual e a politica de deploys?")]
})

print("=== RESULTADO FINAL ===")
messages = result.get("messages", []) if isinstance(result, dict) else []
if messages:
    last_msg = messages[-1]
    content = getattr(last_msg, 'content', None)
    if isinstance(content, list):
        parts = []
        for block in content:
            if hasattr(block, 'text'):
                parts.append(block.text)
        content = " | ".join(parts)
    print(f"Mensagem final: {content if content else '(vazio)'}")
else:
    print("Nenhuma mensagem no resultado")
    print("Resultado bruto keys:", list(result.keys()) if isinstance(result, dict) else "N/A")
