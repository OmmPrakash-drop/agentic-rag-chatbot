import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from guardrails import is_relevant

def test_relevant_chunks():
    chunks = [{"score": 0.8, "text": "relevant", "source": "a.txt"}]
    assert is_relevant("question", chunks, threshold=0.4) is True

def test_irrelevant_chunks():
    chunks = [{"score": 0.1, "text": "not relevant", "source": "a.txt"}]
    assert is_relevant("question", chunks, threshold=0.4) is False

def test_empty_chunks():
    assert is_relevant("question", [], threshold=0.4) is False

if __name__ == "__main__":
    test_relevant_chunks()
    test_irrelevant_chunks()
    test_empty_chunks()
    print("All guardrail tests passed!")