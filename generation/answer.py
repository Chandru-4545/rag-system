import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SYSTEM_PROMPT = """You are a helpful assistant that answers questions using only the provided context.

Rules:
- Answer ONLY using the context below. Do not use outside knowledge.
- Always cite your source like this: [Source: filename, chunk N]
- If the context only partially answers the question, say what you know and clearly state what is missing.
- If the context does not answer the question at all, say: "I don't have enough information to answer this."
- Never guess or make up information."""


def answer(question: str, chunks: list[dict]) -> str:
    """Generate a cited answer from retrieved chunks using Groq."""
    if not chunks:
        return "I couldn't find any relevant documents to answer your question."

    context = "\n\n".join(
        f"[Source: {c['source']}, chunk {c['chunk_id']}]\n{c['text']}"
        for c in chunks
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
        max_tokens=1024,
        temperature=0.1,  # low temperature = more factual, less creative
    )

    return response.choices[0].message.content
