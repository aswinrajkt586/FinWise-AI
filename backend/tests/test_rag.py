# Tests for the first RAG text-chunking behaviour.

import pytest
from services.rag import split_into_chunks

def test_empty_text_returns_no_chunks():
    assert split_into_chunks("") == []

def test_invalid_overlap_is_rejected():
    with pytest.raises(ValueError):
        split_into_chunks("hello", chunk_size=100, overlap=100)
