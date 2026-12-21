import re
import sys
from pathlib import Path


def chunk_text(text: str, source: str = "unknown") -> list:
    """Split text into overlapping chunks with source metadata."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunk_size = 1000
    overlap = 200
    step = max(chunk_size - overlap, 1)
    chunks = []

    for i in range(0, len(sentences), step):
        chunk = sentences[i:i + chunk_size]
        if chunk:
            chunk_text_str = " ".join(chunk)
            chunks.append({
                "text": chunk_text_str,
                "source": source,
                "chunk_id": f"{source}_{i}"
            })
    return chunks


if __name__ == "__main__":
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding='utf-8')
        chunks = chunk_text(text, Path(sys.argv[1]).stem)
        print(f"Created {len(chunks)} chunks from {Path(sys.argv[1]).name}")
        if chunks:
            print(f"First chunk preview: {chunks[0]['text'][:100]}...")