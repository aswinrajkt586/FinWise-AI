from services.rag import split_into_chunks


def test_split_into_chunks():
    text = "A" * 2000

    chunks = split_into_chunks(text)

    assert len(chunks) == 3
    assert len(chunks[0]) == 800
    assert len(chunks[1]) == 800
    assert len(chunks[2]) == 600


def test_chunk_overlap():
    text = "A" * 1000

    chunks = split_into_chunks(text)

    assert chunks[0][-100:] == chunks[1][:100]


def test_empty_text():
    assert split_into_chunks("") == []


def test_invalid_chunk_size():
    try:
        split_into_chunks("Hello", chunk_size=100, overlap=100)
        assert False
    except ValueError:
        assert True