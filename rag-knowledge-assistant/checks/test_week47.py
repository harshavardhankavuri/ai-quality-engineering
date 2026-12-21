import pytest

from week47_chunking.chunking import chunk_document, evaluate, top_chunk
from week47_chunking.exercises import count_cut_sentences, fixed_chunks, sentence_chunks

TEXT = "Refunds take 5 days. Express costs 6 pounds. Call us!"


def test_fixed_chunks():
    assert fixed_chunks("abcdefghij", 4) == ["abcd", "efgh", "ij"]
    assert fixed_chunks("abcdefghij", 4, 1) == ["abcd", "defg", "ghij"]
    assert fixed_chunks("abc", 9, 2) == ["abc"]
    assert fixed_chunks("", 4) == []


@pytest.mark.parametrize("overlap", [4, 5, -1])
def test_fixed_chunks_rejects_bad_overlap(overlap):
    with pytest.raises(ValueError):
        fixed_chunks("abcdef", 4, overlap)


def test_sentence_chunks():
    assert sentence_chunks(TEXT, 44) == ["Refunds take 5 days. Express costs 6 pounds.", "Call us!"]
    assert sentence_chunks(TEXT, 43) == ["Refunds take 5 days.", "Express costs 6 pounds. Call us!"]
    assert sentence_chunks("A long sentence here. Ok.", 5) == ["A long sentence here.", "Ok."]


def test_count_cut_sentences():
    assert count_cut_sentences(TEXT, fixed_chunks(TEXT, 22)) == 1
    assert count_cut_sentences(TEXT, sentence_chunks(TEXT, 30)) == 0


def test_chunk_document_keeps_metadata():
    metadata = {"audience": "staff"}
    chunks = chunk_document("a.md", "xxyy", lambda text: [text[:2], text[2:]], metadata)
    assert chunks[1] == {"id": "a.md#1", "source": "a.md", "position": 1, "text": "yy", "metadata": metadata}
    chunks[0]["metadata"]["audience"] = "public"
    assert chunks[1]["metadata"] == {"audience": "staff"} == metadata
    assert chunk_document("a.md", "x", lambda text: [text])[0]["metadata"] == {}


def test_top_chunk():
    chunks = [{"text": "Call us!"}, {"text": "Express costs 6 pounds."}]
    assert top_chunk("What does EXPRESS cost?", chunks)["text"] == "Express costs 6 pounds."
    assert top_chunk("xyz", chunks)["text"] == "Call us!"


def test_evaluate():
    result = evaluate({"a.md": TEXT}, lambda text: sentence_chunks(text, 25),
                      [("express costs?", "6 pounds"), ("refunds?", "9 days")])
    assert result == {"chunks": 3, "average_size": 17.0, "cut_sentences": 0, "hit_rate": 0.5}
