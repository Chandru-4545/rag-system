from sentence_transformers import SentenceTransformer

# Loads once, cached for all subsequent calls
# Downloads ~440MB on first run, then uses local cache
_model = SentenceTransformer("BAAI/bge-base-en-v1.5")


def embed(text: str) -> list[float]:
    """Convert text to a 768-dim embedding vector."""
    return _model.encode(text, normalize_embeddings=True).tolist()


def embed_batch(texts: list[str]) -> list[list[float]]:
    """Embed multiple texts at once — faster than calling embed() in a loop."""
    return _model.encode(texts, normalize_embeddings=True, batch_size=32).tolist()
