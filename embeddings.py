from sentence_transformers import SentenceTransformer
import numpy as np
import os
import config


class EmbeddingModel:
    def __init__(self, model_name: str = None):
        self.model_name = model_name or config.EMBED_MODEL
        self.model = SentenceTransformer(self.model_name)

    def embed_texts(self, texts: list) -> np.ndarray:
        return self.model.encode(texts, show_progress_bar=True)

    def embed_query(self, text: str) -> np.ndarray:
        return self.model.encode([text])[0]