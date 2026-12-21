import pytest

from week31_attention.exercises import attend, attention_weights, causal_mask, softmax


def test_softmax():
    assert softmax([0, 0]) == [0.5, 0.5]
    weights = softmax([2.0, 1.0, 0.0])
    assert weights == pytest.approx([0.6652, 0.2447, 0.0900], abs=1e-4)
    assert sum(weights) == pytest.approx(1.0)


def test_softmax_with_large_scores():
    assert softmax([1000, 1000]) == [0.5, 0.5]


def test_attention_weights():
    weights = attention_weights([1, 0, 0, 0], [[4, 0, 0, 0], [0, 4, 0, 0]])
    assert weights == pytest.approx([0.8808, 0.1192], abs=1e-4)


def test_attend_mixes_values():
    assert attend([0, 0], [[1, 0], [0, 1]], [[10, 0], [20, 2]]) == pytest.approx([15, 1])
    focused = attend([50, 0], [[1, 0], [0, 1]], [[10, 0], [20, 2]])
    assert focused == pytest.approx([10, 0], abs=1e-6)


def test_causal_mask():
    assert causal_mask(3) == [[True, False, False], [True, True, False], [True, True, True]]
