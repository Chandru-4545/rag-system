import os
from dotenv import load_dotenv
load_dotenv()

from ingest.confluence import fetch_all_pages
from ingest.chunk import chunk_document
from vectordb.qdrant import upsert

SPACE = os.environ["CONFLUENCE_SPACE_KEY"]


def run():
    print(f"Fetching pages from Confluence space: {SPACE}")
    pages = fetch_all_pages(SPACE)
    print(f"Found {len(pages)} pages")

    all_chunks = []
    for page in pages:
        chunks = chunk_document(page)
        all_chunks.extend(chunks)

    print(f"Upserting {len(all_chunks)} chunks into Qdrant...")
    upsert(all_chunks)
    print("Confluence sync complete.")


if __name__ == "__main__":
    run()
