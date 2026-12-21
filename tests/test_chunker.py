import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from text_chunker import chunk_text

def test_chunk_text_basic():
    text = "This is sentence one. This is sentence two. This is sentence three."
    chunks = chunk_text(text, "test.txt")
    assert len(chunks) > 0
    assert chunks[0]["source"] == "test.txt"
    assert "text" in chunks[0]

def test_chunk_text_with_overlap():
    long_text = " ".join([f"Sentence {i}." for i in range(1000)])
    chunks = chunk_text(long_text, "long.txt")
    # Should create multiple chunks due to overlap
    assert len(chunks) > 1

def test_chunk_id_format():
    chunks = chunk_text("Hello world.", "doc.pdf")
    assert chunks[0]["chunk_id"].startswith("doc.pdf_")

if __name__ == "__main__":
    test_chunk_text_basic()
    test_chunk_text_with_overlap()
    test_chunk_id_format()
    print("All chunker tests passed!")