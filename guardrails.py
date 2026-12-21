import config


def is_relevant(question: str, retrieved_chunks: list, threshold: float = None) -> bool:
    """Check if retrieved chunks are relevant enough to answer the question.

    With normalized vectors + IndexFlatIP, scores are cosine similarity
    (higher = more relevant, range [-1, 1]). Returns True if the best score
    meets or exceeds the threshold.
    """
    if threshold is None:
        threshold = config.SIMILARITY_THRESHOLD

    if not retrieved_chunks:
        return False

    best_score = max(c.get("score", float('-inf')) for c in retrieved_chunks)
    return best_score >= threshold