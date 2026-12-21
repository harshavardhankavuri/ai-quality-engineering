import pytest

from assessment.broken_metrics import apply_threshold, beats_baseline, recall, rmse, scale, split


def test_recall():
    assert recall(tp=6, fp=2, fn=6) == 0.5
    assert recall(tp=0, fp=3, fn=0) == 0.0


def test_scale_uses_training_range():
    assert scale([0, 10], [5, 20]) == ([0.0, 1.0], [0.5, 2.0])


def test_rmse():
    assert rmse([0, 0], [3, 4]) == pytest.approx(3.5355, abs=1e-4)


def test_apply_threshold():
    assert apply_threshold([0.4, 0.5, 0.6], 0.5) == [0, 1, 1]


def test_beats_baseline():
    assert beats_baseline([1, 2], [3, 4]) is True
    assert beats_baseline([3, 4], [3, 4]) is False


@pytest.mark.parametrize("size, expected", [(1, ([1, 2, 3], [4])), (2, ([1, 2], [3, 4])), (0, ([1, 2, 3, 4], []))])
def test_split(size, expected):
    assert split([1, 2, 3, 4], size) == expected
