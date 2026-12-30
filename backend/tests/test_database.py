# Basic unit test for the document-independent chunking utility.
# Database integration tests will be added after MySQL is running.

from services.rag import split_into_chunks

def test_split_into_chunks_returns_content():
    chunks = split_into_chunks("A" * 1500, chunk_size=800, overlap=100)
    assert len(chunks) == 3
    assert chunks[0].startswith("A")
