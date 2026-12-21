import pytest

from week30_embeddings.exercises import cosine_similarity, dot, rank
from week30_embeddings.similarity import PAIRS, compare, misleading_pairs


def test_dot():
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    with pytest.raises(ValueError):
        dot([1], [1, 2])


@pytest.mark.parametrize("a, b, expected", [
    ([1, 2], [10, 20], 1.0), ([1, 0], [0, 1], 0.0), ([1, 0], [-1, 0], -1.0), ([0, 0], [1, 1], 0.0),
])
def test_cosine_similarity(a, b, expected):
    assert cosine_similarity(a, b) == pytest.approx(expected)


def test_rank():
    items = {"far": [0, 1], "near": [2, 0.1], "also far": [0, 5]}
    assert rank([1, 0], items) == ["near", "also far", "far"]


def test_compare_offline():
    assert compare("Test passed", "test PASSED") == pytest.approx(1.0)
    assert compare("login failed", "bananas") == 0.0


def test_word_overlap_gets_it_backwards():
    scores = {first + second: compare(first, second) for _, first, second in PAIRS}
    related, unrelated, opposite, number = scores.values()
    assert opposite > related and number > related


def test_compare_uses_the_given_model():
    seen = []

    def embed(texts):
        seen.extend(texts)
        return [[1.0, 0.0], [1.0, 1.0]]

    assert compare("a", "b", embed) == pytest.approx(0.7071, abs=1e-4)
    assert seen == ["a", "b"]


def test_misleading_pairs():
    rows = misleading_pairs(PAIRS, 0.7)
    assert len(rows) == 2 and all(row[2] >= 0.7 for row in rows)
    assert misleading_pairs(PAIRS, 1.01) == []
