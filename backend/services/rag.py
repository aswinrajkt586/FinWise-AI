# RAG service: split document text, create embeddings and retrieve relevant chunks.
# This is an intentionally small placeholder. FAISS indexing comes after basic chat works.

def split_into_chunks(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

# TODO: add embedding model, FAISS index save/load, and similarity retrieval.
