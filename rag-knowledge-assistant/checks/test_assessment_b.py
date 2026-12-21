import pytest

from assessment.broken_rag import (
    chunk,
    faithfulness,
    invalid_citations,
    search,
    should_answer,
    update_document,
)


def test_chunk():
    assert chunk("abcdefghij", 4, 1) == ["abcd", "defg", "ghij"]


def test_search():
    chunks = [{"id": 1, "score": 0.9, "roles": ["staff"]}, {"id": 2, "score": 0.5, "roles": ["customer"]},
              {"id": 3, "score": 0.7, "roles": ["customer", "staff"]}]
    assert [c["id"] for c in search(chunks, "customer", 1)] == [3]
    assert [c["id"] for c in search(chunks, "staff", 2)] == [1, 3]


def test_invalid_citations():
    assert invalid_citations("Yes [a.md#0]. Also [b.md#9].", ["a.md#0"]) == ["b.md#9"]
    assert invalid_citations("Yes [a.md#0].", ["a.md#0"]) == []


def test_update_document():
    index = {"a#0": "old", "a#1": "old", "ab#0": "keep"}
    update_document(index, "a", ["new"])
    assert index == {"a#0": "new", "ab#0": "keep"}


def test_faithfulness():
    assert faithfulness({"x": True, "y": False}) == 0.5
    assert faithfulness({}) is None


@pytest.mark.parametrize("scores, expected", [([0.9, 0.1], True), ([0.1], False), ([], False)])
def test_should_answer(scores, expected):
    assert should_answer(scores, 0.5) is expected
