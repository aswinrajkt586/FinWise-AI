import os
import json
import faiss
import numpy as np

from google import genai


VECTOR_STORE_PATH = "/app/storage/vector_store/conversations"


def get_conversation_paths(conversation_id: int):
    folder = os.path.join(
        VECTOR_STORE_PATH,
        str(conversation_id)
    )

    return {
        "folder": folder,
        "index": os.path.join(folder, "finwise.index"),
        "metadata": os.path.join(folder, "metadata.json")
    }


def split_into_chunks(
    text: str,
    chunk_size: int = 800,
    overlap: int = 100
) -> list[str]:

    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")

    chunks = []

    start = 0

    while start < len(text):
        chunk = text[start:start + chunk_size].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def generate_embeddings(chunks: list[str]) -> np.ndarray:

    if not chunks:
        return np.empty((0, 3072), dtype="float32")

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured")

    client = genai.Client(api_key=api_key)

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunks
    )

    return np.array(
        [embedding.values for embedding in response.embeddings],
        dtype="float32"
    )


def add_document_to_index(
    conversation_id: int,
    filename: str,
    text: str
) -> int:

    chunks = split_into_chunks(text)

    if not chunks:
        raise ValueError("No text available for indexing")

    paths = get_conversation_paths(conversation_id)

    os.makedirs(paths["folder"], exist_ok=True)

    embeddings = generate_embeddings(chunks)

    if os.path.exists(paths["index"]):
        index = faiss.read_index(paths["index"])

        with open(paths["metadata"], "r", encoding="utf-8") as file:
            metadata = json.load(file)

    else:
        index = faiss.IndexFlatL2(embeddings.shape[1])
        metadata = []

    if index.d != embeddings.shape[1]:
        raise ValueError("Embedding dimensions do not match")

    index.add(embeddings)

    for chunk in chunks:
        metadata.append({
            "filename": filename,
            "text": chunk
        })

    faiss.write_index(index, paths["index"])

    with open(paths["metadata"], "w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=2)

    return len(chunks)


def search_similar_chunks(
    conversation_id: int,
    query: str,
    top_k: int = 5
) -> list[dict]:

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    paths = get_conversation_paths(conversation_id)

    if not os.path.exists(paths["index"]):
        return []

    index = faiss.read_index(paths["index"])

    with open(paths["metadata"], "r", encoding="utf-8") as file:
        metadata = json.load(file)

    query_embedding = generate_embeddings([query])

    k = min(top_k, index.ntotal)

    if k == 0:
        return []

    distances, indices = index.search(query_embedding, k)

    return [
        metadata[i]
        for i in indices[0]
        if i >= 0
    ]