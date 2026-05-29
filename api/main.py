import os
import shutil
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ingest.extract import extract
from ingest.chunk import chunk_document
from vectordb.qdrant import upsert
from retrieval.search import retrieve
from generation.answer import answer

app = FastAPI(title="Document Q&A API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "/tmp/rag_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

SUPPORTED_TYPES = {"pdf", "docx", "html", "htm"}


# ── Models ────────────────────────────────────────────────────────────────────

class QuestionRequest(BaseModel):
    question: str

class SourceRef(BaseModel):
    source: str
    chunk_id: int
    url: str = ""

class AnswerResponse(BaseModel):
    answer: str
    sources: list[SourceRef]


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    """Upload a PDF, DOCX, or HTML file and index it into Qdrant."""
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if ext not in SUPPORTED_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: .{ext}. Supported: {SUPPORTED_TYPES}",
        )

    dest = f"{UPLOAD_DIR}/{file.filename}"
    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)

    doc = extract(dest)
    chunks = chunk_document(doc)
    upsert(chunks)

    return {
        "status": "ok",
        "filename": file.filename,
        "chunks_indexed": len(chunks),
    }


@app.post("/ask", response_model=AnswerResponse)
async def ask(req: QuestionRequest):
    """Ask a question — retrieves relevant chunks and returns a cited answer."""
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    chunks = retrieve(req.question)
    reply = answer(req.question, chunks)

    sources = [
        SourceRef(
            source=c["source"],
            chunk_id=c["chunk_id"],
            url=c.get("url", ""),
        )
        for c in chunks
    ]

    return AnswerResponse(answer=reply, sources=sources)


@app.post("/sync/confluence")
async def sync_confluence():
    """Re-index all pages from Confluence. Run this nightly or after big updates."""
    from ingest.run_confluence import run
    run()
    return {"status": "sync complete"}
