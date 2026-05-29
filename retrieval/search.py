from sentence_transformers import CrossEncoder
from vectordb.qdrant import search

# Cross-encoder for precise reranking — runs locally, no API needed
_reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def retrieve(question: str, top_k: int = 5) -> list[dict]:
    """
    Two-stage retrieval:
    1. Vector search — fast, cast a wide net (top 20)
    2. Cross-encoder rerank — slow but precise, return top_k
    """
    # Stage 1: vector search
    candidates = search(question, limit=20)

    if not candidates:
        return []

    # Stage 2: rerank using cross-encoder
    pairs = [(question, c["text"]) for c in candidates]
    scores = _reranker.predict(pairs)

    ranked = sorted(zip(scores, candidates), key=lambda x: x[0], reverse=True)
    return [chunk for _, chunk in ranked[:top_k]]
