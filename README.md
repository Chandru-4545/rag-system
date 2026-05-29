# Document Q&A System

A full-stack RAG (Retrieval-Augmented Generation) pipeline that lets you ask natural language questions over your internal documents — PDFs, Word files, and Confluence pages — and get accurate, cited answers.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-green)
![React](https://img.shields.io/badge/React-18-61dafb)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama%203.3-orange)
![Qdrant](https://img.shields.io/badge/VectorDB-Qdrant-red)

---

## How it works

```
PDF / DOCX / Confluence
        ↓
   Text Extraction
        ↓
  Chunking (512 tokens, 64 overlap)
        ↓
  Embed with BAAI/bge-base-en-v1.5 (local, free)
        ↓
  Store in Qdrant vector DB
        ↓
  User Question → Embed → Vector Search (top 20)
        ↓
  Cross-Encoder Reranking → Top 5 chunks
        ↓
  Groq Llama 3.3 → Cited Answer
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq API — `llama-3.3-70b-versatile` |
| Embeddings | `BAAI/bge-base-en-v1.5` (local, free, 768 dims) |
| Reranker | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Vector DB | Qdrant (Docker) |
| Backend | FastAPI + Uvicorn |
| Frontend | React + Vite |
| Doc parsing | PyMuPDF, python-docx, BeautifulSoup |
| Confluence | atlassian-python-api |

---

## Project Structure

```
rag-system/
├── .env.example               ← copy to .env and fill in your keys
├── .gitignore
├── requirements.txt
├── README.md
├── ingest/
│   ├── extract.py             ← PDF, DOCX, HTML text extraction
│   ├── chunk.py               ← recursive text splitter (512 tokens, 64 overlap)
│   ├── embed.py               ← local BAAI/bge-base embeddings
│   ├── confluence.py          ← Confluence page fetcher
│   └── run_confluence.py      ← full Confluence ingest script
├── vectordb/
│   └── qdrant.py              ← Qdrant setup, upsert, search
├── retrieval/
│   └── search.py              ← vector search + cross-encoder reranking
├── generation/
│   └── answer.py              ← Groq LLM answer generation with citations
├── api/
│   └── main.py                ← FastAPI app (ingest, ask, sync, health)
└── rag-ui/                    ← React + Vite frontend
    ├── src/
    │   ├── api.js
    │   ├── App.jsx
    │   └── components/
    │       ├── ChatWindow.jsx
    │       ├── MessageBubble.jsx
    │       ├── InputBar.jsx
    │       └── UploadPanel.jsx
    ├── index.html
    ├── vite.config.js
    └── package.json
```

---

## Setup & Installation

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker Desktop (for Qdrant)
- A free [Groq API key](https://console.groq.com)

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/rag-system.git
cd rag-system
```

### 2. Set up environment variables

```bash
cp .env.example .env
```

Open `.env` and fill in your values:

```
GROQ_API_KEY=gsk_...          # from console.groq.com
CONFLUENCE_URL=https://yourcompany.atlassian.net
CONFLUENCE_EMAIL=you@company.com
CONFLUENCE_API_TOKEN=...       # from id.atlassian.com → Security → API tokens
CONFLUENCE_SPACE_KEY=ENG
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Qdrant (Docker)

```bash
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant
```

> **No Docker?** Change one line in `vectordb/qdrant.py`:
> ```python
> db = QdrantClient(path="./qdrant_data")  # saves to local folder
> ```

### 5. Start the backend

```bash
uvicorn api.main:app --reload --port 8000
```

API docs available at: http://localhost:8000/docs

### 6. Start the frontend

Open a second terminal:

```bash
cd rag-ui
npm install
npm run dev
```

Frontend available at: http://localhost:5173

---

## Usage

### Upload documents via UI
Go to `http://localhost:5173` and drag a PDF, DOCX, or HTML file into the upload panel.

### Upload via API
```bash
curl -F "file=@yourfile.pdf" http://localhost:8000/ingest
```

### Ask a question via UI
Type your question in the chat box. Answers include source citations you can click.

### Ask via API
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the refund policy?"}'
```

### Sync Confluence pages
```bash
python -m ingest.run_confluence
```

Or trigger via API:
```bash
curl -X POST http://localhost:8000/sync/confluence
```

### Schedule nightly Confluence sync (cron)
```
0 2 * * * cd /path/to/rag-system && python -m ingest.run_confluence
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `POST` | `/ingest` | Upload and index a file |
| `POST` | `/ask` | Ask a question, get a cited answer |
| `POST` | `/sync/confluence` | Re-index all Confluence pages |

---

## Key Design Decisions

| Decision | Choice | Reason |
|---|---|---|
| LLM | Groq llama-3.3-70b | Fast inference, generous free tier |
| Embeddings | BAAI/bge-base-en-v1.5 | Free, local, strong semantic quality |
| Vector DB | Qdrant | Open source, self-hostable |
| Chunk size | 512 tokens | Semantically focused, fits LLM context |
| Chunk overlap | 64 tokens | Prevents answers split at boundaries |
| Retrieval | Vector search → rerank | Wide recall + precise top-5 |

---

## Environment Variables Reference

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Groq API key from console.groq.com |
| `CONFLUENCE_URL` | Only for Confluence | Your Atlassian cloud URL |
| `CONFLUENCE_EMAIL` | Only for Confluence | Your login email |
| `CONFLUENCE_API_TOKEN` | Only for Confluence | API token from id.atlassian.com |
| `CONFLUENCE_SPACE_KEY` | Only for Confluence | Space key e.g. ENG, HR |
| `QDRANT_HOST` | No | Defaults to localhost |
| `QDRANT_PORT` | No | Defaults to 6333 |

---

## Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "add my feature"`
4. Push: `git push origin feature/my-feature`
5. Open a Pull Request

---

## License

MIT
