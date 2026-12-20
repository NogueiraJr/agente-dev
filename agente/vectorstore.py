"""Vector store baseado em Chroma (chromadb)."""
from __future__ import annotations

import chromadb


class VectorStore:
    """Encapsula a coleção Chroma e oferece busca por similaridade.

    Note: A Chroma 1.5.9 tem um bug de tokenizer no embedding function
    ONNX padrão. Por isso, criamos uma função de embedding personalizada que
    usa os embeddings fornecidos pelo LangChain (Ollama/OpenAI), contornando
    o bug do tokenizer.
    """

    class _CustomEmbeddingFunction:
        """Função de embedding personalizada que delega ao embedder do LangChain."""

        def __init__(self, embeddings):
            self.embed_method = embeddings.embed_documents
            self.embed_query_method = embeddings.embed_query
            # Chroma requer um método 'name()' que retorne o nome do embedder
            self._name = getattr(embeddings, '__class__', type('X', (), {'__name__': 'custom'})).__name__

        def name(self):
            """Método chamado pela Chroma para obter o nome da função."""
            return self._name

        def __call__(self, input):
            """Chroma chama __call__ ao adicionar documentos."""
            if isinstance(input, str):
                return self.embed_query_method(input)
            elif isinstance(input, list) and len(input) > 0 and isinstance(input[0], str):
                return self.embed_method(input)
            return [[0.1] * 384]  # fallback

    def __init__(self, path: str, embeddings):
        self.client = chromadb.PersistentClient(path=path)
        # Usa embedding function personalizada para contornar bug de tokenizer
        # da Chroma 1.5.9 (onnx_mini_lm_l6_v2 tokenizer incompatível)
        self.collection = self.client.get_or_create_collection(
            "documents", embedding_function=self._CustomEmbeddingFunction(embeddings)
        )
        self.embeddings = embeddings

    def add_texts(self, texts: list[str], metadatas: list[dict]) -> None:
        """Adiciona textos com seus metadados."""
        embeddings = self.embeddings.embed_documents(texts)
        self.collection.add(
            ids=[str(i) for i in range(len(texts))],
            documents=texts,
            metadatas=metadatas,
        )

    def similarity_search(self, query: str, top_k: int) -> list[str]:
        """Retorna os top_k textos mais similares à query."""
        q_emb = self.embeddings.embed_query(query)
        results = self.collection.query(query_embeddings=[q_emb], n_results=top_k)
        docs = results.get("documents", [[]])[0]
        return list(docs)
