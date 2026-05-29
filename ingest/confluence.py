import os
from atlassian import Confluence
from bs4 import BeautifulSoup

cf = Confluence(
    url=os.environ["CONFLUENCE_URL"],
    username=os.environ["CONFLUENCE_EMAIL"],
    password=os.environ["CONFLUENCE_API_TOKEN"],
    cloud=True,
)


def fetch_all_pages(space_key: str) -> list[dict]:
    """Fetch and clean all pages from a Confluence space."""
    pages = []
    start = 0

    while True:
        batch = cf.get_all_pages_from_space(
            space_key,
            start=start,
            limit=50,
            expand="body.storage,version",
        )
        if not batch:
            break

        for p in batch:
            html = p["body"]["storage"]["value"]
            text = BeautifulSoup(html, "html.parser").get_text("\n")
            if text.strip():
                pages.append({
                    "text": text,
                    "source": p["title"],
                    "type": "confluence",
                    "url": os.environ["CONFLUENCE_URL"] + p["_links"]["webui"],
                })

        print(f"  Fetched {start + len(batch)} pages so far...")
        start += 50

    return pages
