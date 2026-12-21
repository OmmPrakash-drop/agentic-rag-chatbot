import os
import pickle
import numpy as np
from pathlib import Path
import faiss

INDEX_DIR = "faiss_index"


class VectorStore:
    def __init__(self, dimension: int):
        self.dimension = dimension
        # Inner product index over L2-normalized vectors == cosine similarity.
        self.index = faiss.IndexFlatIP(dimension)
        self.metadata = []  # list of dicts: {text, source, chunk_id}

    def _normalize(self, vectors: np.ndarray) -> np.ndarray:
        vectors = np.asarray(vectors).astype('float32')
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return vectors / norms

    def add(self, vectors: np.ndarray, metadata_list: list):
        vectors = self._normalize(vectors)
        self.index.add(vectors)
        self.metadata.extend(metadata_list)

    def search(self, query_vector: np.ndarray, top_k: int = 4):
        query_vector = np.asarray([query_vector]).astype('float32')
        query_vector = self._normalize(query_vector)
        scores, indices = self.index.search(query_vector, min(top_k, len(self.metadata)))
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.metadata):
                results.append({
                    "text": self.metadata[idx]["text"],
                    "source": self.metadata[idx]["source"],
                    "score": float(score)
                })
        return results

    def save(self, path: str = INDEX_DIR):
        os.makedirs(path, exist_ok=True)
        faiss.write_index(self.index, os.path.join(path, "index.faiss"))
        with open(os.path.join(path, "metadata.pkl"), "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self, path: str = INDEX_DIR):
        self.index = faiss.read_index(os.path.join(path, "index.faiss"))
        with open(os.path.join(path, "metadata.pkl"), "rb") as f:
            self.metadata = pickle.load(f)

    def is_empty(self):
        return self.index.ntotal == 0
