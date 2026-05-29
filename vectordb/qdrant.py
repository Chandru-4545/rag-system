import os
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from ingest.embed import embed, embed_batch

COLLECTION = "docs"
VECTOR_SIZE = 768  # BAAI/bge-base-en-v1.5 output dimensions

db = QdrantClient(
    host=os.environ.get("QDRANT_HOST", "localhost"),
    port=int(os.environ.get("QDRANT_PORT", 6333)),
)


def ensure_collection():
    """Create the Qdrant collection if it doesn't exist."""
    existing = [c.name for c in db.get_collections().collections]
    if COLLECTION not in existing:
        db.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(
                size=VECTOR_SIZE,
                distance=Distance.COSINE,
            ),
        )
        print(f"Created collection: {COLLECTION}")


def upsert(chunks: list[dict]):
    """Embed and store a list of chunks in Qdrant."""
    ensure_collection()

    texts = [c["text"] for c in chunks]
    vectors = embed_batch(texts)

    points = [
        PointStruct(
            id=i,
            vector=vectors[i],
            payload=chunks[i],
        )
        for i in range(len(chunks))
    ]

    # Upload in batches of 100
    batch_size = 100
    for i in range(0, len(points), batch_size):
        db.upsert(collection_name=COLLECTION, points=points[i:i+batch_size])
        print(f"  Upserted {min(i+batch_size, len(points))}/{len(points)} chunks")


def search(query: str, limit: int = 20) -> list[dict]:
    """Search Qdrant for the most relevant chunks."""
    query_vector = embed(query)
    hits = db.search(
        collection_name=COLLECTION,
        query_vector=query_vector,
        limit=limit,
    )
    return [hit.payload for hit in hits]
