"""Memória de conversa (com limites de tamanho)."""
from __future__ import annotations


class ConversationMemory:
    """Armazena os últimos N mensagens."""

    def __init__(self, max_messages: int = 20):
        self.max_messages = max_messages
        self.messages: list[dict] = []

    def add(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]

    def get(self) -> list[dict]:
        return self.messages
