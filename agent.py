from document_loader import load_documents
from text_chunker import chunk_text
from embeddings import EmbeddingModel
from vector_store import VectorStore
from guardrails import is_relevant
from rag_chain import build_prompt, generate_answer
import config


class AgenticDocQA:
    def __init__(self):
        self.embeddings = EmbeddingModel()
        self.vector_store = None

    def ingest_documents(self, file_paths: list):
        """Load, chunk, embed, and store documents."""
        documents = load_documents(file_paths)

        all_chunks = []
        for text, source in documents:
            chunks = chunk_text(text, source)
            all_chunks.extend(chunks)

        if not all_chunks:
            raise ValueError("No documents were successfully loaded.")

        texts = [c["text"] for c in all_chunks]
        vectors = self.embeddings.embed_texts(texts)

        dimension = vectors.shape[1]
        self.vector_store = VectorStore(dimension)

        metadata = [
            {"text": c["text"], "source": c["source"], "chunk_id": c["chunk_id"]}
            for c in all_chunks
        ]
        self.vector_store.add(vectors, metadata)
        self.vector_store.save()

        return len(all_chunks)

    def load_index(self):
        """Load existing FAISS index from disk."""
        self.vector_store = VectorStore(dimension=384)
        self.vector_store.load()

    def query_agent(self, question: str) -> dict:
        """Process a user question and return answer with sources."""
        if self.vector_store is None:
            self.load_index()

        if self.vector_store.is_empty():
            return {
                "answer": "No documents have been uploaded yet.",
                "sources": []
            }

        query_vector = self.embeddings.embed_query(question)
        retrieved = self.vector_store.search(query_vector, top_k=config.TOP_K)

        if not is_relevant(question, retrieved):
            return {
                "answer": "Not mentioned in the provided documents.",
                "sources": []
            }

        prompt = build_prompt(question, retrieved)
        answer = generate_answer(prompt)

        sources = [
            {"source": c["source"], "text": c["text"][:200]}
            for c in retrieved
        ]

        return {
            "answer": answer,
            "sources": sources
        }


if __name__ == "__main__":
    agent = AgenticDocQA()
    agent.ingest_documents(["data/sample_policy.txt"])
    result = agent.query_agent("What is the company policy on remote work?")
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])