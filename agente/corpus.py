"""Utilitários para carregar e dividir os documentos do corpus."""
from pathlib import Path


def load_documents(corpus_dir: str) -> list[str]:
    """Lê todos os arquivos .md do diretório (não recursivo).

    Args:
        corpus_dir: Caminho para o diretório de documentos.

    Returns:
        Lista com o conteúdo de cada .md encontrado.

    Raises:
        FileNotFoundError: Se o diretório não existir.
    """
    p = Path(corpus_dir)
    if not p.is_dir():
        raise FileNotFoundError(f"Diretório não encontrado: {corpus_dir}")
    docs = []
    for f in sorted(p.glob("*.md")):
        docs.append(f.read_text(encoding="utf-8"))
    return docs


def split_chunks(text: str, max_chars: int = 800) -> list[str]:
    """Divide o texto em chunks por parágrafos (separador duplo newline).

    Args:
        text: Conteúdo do documento.
        max_chars: Tamanho máximo de cada chunk (não utilizado, apenas documentação).

    Returns:
        Lista de chunks (strings não vazias).
    """
    chunks = [c.strip() for c in text.split("\n\n") if c.strip()]
    if not chunks and text.strip():
        chunks = [text.strip()]
    return chunks
