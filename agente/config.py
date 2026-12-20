"""Configurações do projeto, lidas de variáveis de ambiente."""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Configurações do agente."""

    ollama_host: str = "http://127.0.0.1:11434"
    llm_provider: str = "ollama"  # "ollama" | "openai" | "semantic_kernel"
    chat_model: str = "qwen2.5-coder:3b"
    embedding_model: str = "all-minilm"
    corpus_dir: str = "corpus"
    vectorstore_path: str = "data/chroma"
    top_k: int = 3
    max_messages: int = 20

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            ollama_host=os.getenv("OLLAMA_HOST", cls.ollama_host),
            llm_provider=os.getenv("LLM_PROVIDER", cls.llm_provider),
            chat_model=os.getenv("CHAT_MODEL", cls.chat_model),
            embedding_model=os.getenv("EMBEDDING_MODEL", cls.embedding_model),
            corpus_dir=os.getenv("CORPUS_DIR", cls.corpus_dir),
            vectorstore_path=os.getenv("VECTORSTORE_PATH", cls.vectorstore_path),
            top_k=int(os.getenv("TOP_K", cls.top_k)),
            max_messages=int(os.getenv("MAX_MESSAGES", cls.max_messages)),
        )


def get_settings() -> Settings:
    """Retorna as configurações atuais."""
    return Settings.from_env()
