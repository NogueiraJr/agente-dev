"""Retriever sobre a vector store."""


class Retriever:
    """Busca os chunks mais relevantes para uma query."""

    def __init__(self, vectorstore, top_k: int):
        self.vectorstore = vectorstore
        self.top_k = top_k

    def search(self, query: str, top_k: int | None = None) -> list[str]:
        """Retorna os chunks mais relevantes para a query.

        Args:
            query: Pergunta ou texto de busca.
            top_k: Número máximo de resultados (usa o valor padrão se None).

        Returns:
            Lista de chunks (strings).
        """
        k = top_k if top_k is not None else self.top_k
        return self.vectorstore.similarity_search(query, k)
