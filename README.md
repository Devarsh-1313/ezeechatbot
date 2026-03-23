# EzeeChatBot API

## Setup

1. Install dependencies
pip install -r requirements.txt

2. Run Ollama
ollama run mistral
ollama run nomic-embed-text

3. Start server
uvicorn app.main:app --reload

---

## Design Decisions

- FAISS used for local fast vector search
- Chunking uses overlap for context continuity
- Strict prompt prevents hallucination

---

## Future Improvements

- Hybrid search (BM25 + vector)
- Better chunking (semantic)
- Redis caching