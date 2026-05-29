import fitz  # pymupdf
from docx import Document
from bs4 import BeautifulSoup


def extract(filepath: str) -> dict:
    """Extract text from PDF, DOCX, or HTML file."""
    ext = filepath.rsplit(".", 1)[-1].lower()

    if ext == "pdf":
        doc = fitz.open(filepath)
        pages = []
        for i, page in enumerate(doc):
            text = page.get_text()
            if text.strip():
                pages.append(text)
        return {
            "text": "\n\n".join(pages),
            "source": filepath.split("/")[-1],
            "type": "pdf",
        }

    elif ext == "docx":
        doc = Document(filepath)
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return {
            "text": "\n".join(paragraphs),
            "source": filepath.split("/")[-1],
            "type": "docx",
        }

    elif ext in ("html", "htm"):
        with open(filepath, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
        text = soup.get_text(separator="\n")
        return {
            "text": text,
            "source": filepath.split("/")[-1],
            "type": "html",
        }

    else:
        raise ValueError(f"Unsupported file type: .{ext}")
