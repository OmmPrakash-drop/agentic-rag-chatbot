# Agentic Document Q&A (RAG) Chatbot

A self-hosted AI agent that ingests PDF/txt documents, answers questions with source citations, and refuses to answer when information is missing (anti-hallucination guardrail).

Built for Algen AI campus hiring — demonstrates LLMs, prompts, RAG agents, GitHub project building, and comfort with AI coding assistants.

## Stack

- Python 3.10+
- LangChain (text splitting, retrieval, prompt building)
- FAISS (local vector store — no cloud setup)
- sentence-transformers (all-MiniLM-L6-v2 embeddings)
- Ollama (llama3 — local LLM, zero cost)
- Streamlit (UI)
- pypdf (PDF loading)

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy env config
cp .env.example .env
# Edit .env if you want to use OpenAI/Anthropic instead of Ollama

# 3. Start Ollama and pull the model
ollama pull llama3

# 4. Run the app
streamlit run app.py
```

## Features

- Upload PDF or TXT documents via the sidebar
- Chat interface to ask questions about your documents
- Answers cite source filenames
- Anti-hallucination: answers "Not mentioned in the provided documents." when info is absent
- FAISS index persists to disk for reuse

## Files

| File | Purpose |
|------|---------|
| `app.py` | Streamlit UI |
| `agent.py` | Orchestrator (ingest + query) |
| `document_loader.py` | PDF/txt text extraction |
| `text_chunker.py` | Overlapping text chunking |
| `embeddings.py` | Sentence-transformers embeddings |
| `vector_store.py` | FAISS index build/save/load/search |
| `guardrails.py` | Anti-hallucination relevance check |
| `rag_chain.py` | Prompt building + LLM call |
| `config.py` | All constants |
| `utils.py` | Source formatting helpers |
| `tests/` | Unit tests |

## License

MIT