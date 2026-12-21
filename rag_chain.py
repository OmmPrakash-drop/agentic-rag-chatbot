import ollama
import config


def build_prompt(question: str, context_chunks: list) -> str:
    context = "\n\n".join([
        f"[Source: {c['source']}] {c['text']}"
        for c in context_chunks
    ])

    prompt = f"""You are a helpful assistant answering questions strictly from the provided document context.

Rules:
1. Answer ONLY using information in the context below.
2. Cite every claim with its source filename like [filename].
3. If the answer is not in the context, reply exactly: "Not mentioned in the provided documents."
4. Do not hallucinate or invent facts.
5. Be concise.

Context:
{context}

Question: {question}
Answer:
"""
    return prompt


def generate_answer(prompt: str) -> str:
    """Call Ollama LLM to generate an answer."""
    response = ollama.chat(
        model=config.OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"].strip()


if __name__ == "__main__":
    # Simple test
    chunks = [
        {"text": "The capital of France is Paris.", "source": "facts.txt"},
        {"text": "Paris is known for the Eiffel Tower.", "source": "travel.txt"}
    ]
    p = build_prompt("What is the capital of France?", chunks)
    print(p[:500])