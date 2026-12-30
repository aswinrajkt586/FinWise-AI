# Responsible for extracting readable text from uploaded documents.
# Keep extraction separate from RAG indexing so each part can be tested.

from io import BytesIO
from pypdf import PdfReader

def extract_pdf_text(pdf_bytes: bytes) -> str:
    reader = PdfReader(BytesIO(pdf_bytes))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()
