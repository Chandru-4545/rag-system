from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,
    chunk_overlap=64,
    separators=["\n\n", "\n", ".", " "],
)


def chunk_document(doc: dict) -> list[dict]:
    """Split a document into overlapping chunks with metadata."""
    chunks = splitter.split_text(doc["text"])
    return [
        {
            "text": chunk,
            "source": doc["source"],
            "type": doc.get("type", "unknown"),
            "url": doc.get("url", ""),
            "chunk_id": i,
        }
        for i, chunk in enumerate(chunks)
        if chunk.strip()
    ]
