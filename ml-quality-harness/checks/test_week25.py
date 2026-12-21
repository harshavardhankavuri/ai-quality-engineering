import pytest

from week25_generalisation import experiments as exp
from week25_generalisation.exercises import diagnose, early_stop_epoch, make_batches


def test_make_batches():
    assert make_batches([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert make_batches([], 2) == []


@pytest.mark.parametrize("losses, patience, expected", [
    ([5, 4, 3], 2, 2), ([5, 3, 4, 4, 1], 2, 1), ([5, 3, 4, 2, 3], 2, 3), ([1], 1, 0), ([2, 2, 2], 2, 0),
])
def test_early_stop_epoch(losses, patience, expected):
    assert early_stop_epoch(losses, patience) == expected


@pytest.mark.parametrize("train, validation, expected", [
    (0.6, 0.6, "underfitting"), (0.99, 0.7, "overfitting"), (0.9, 0.85, "good fit"),
])
def test_diagnose(train, validation, expected):
    assert diagnose(train, validation) == expected


@pytest.fixture(scope="module")
def splits():
    return exp.split_three_ways(*exp.make_data())


def test_split_sizes_and_overlap(splits):
    assert [len(splits[name][1]) for name in ("train", "validation", "test")] == [900, 300, 300]
    rows = [tuple(row) for x, _ in splits.values() for row in x]
    assert len(set(rows)) == 1500


def test_experiments_show_under_and_overfitting(splits):
    rows = {row["depth"]: row for row in exp.run_experiments(splits, [1, 5, None])}
    assert rows[None]["train"] == 1.0
    assert rows[None]["train"] - rows[None]["validation"] > 0.15
    assert rows[1]["train"] < rows[5]["train"]
    assert rows[5]["validation"] > rows[1]["validation"]


def test_choose_uses_validation():
    assert exp.choose([{"depth": 1, "train": 0.7, "validation": 0.7},
                       {"depth": 4, "train": 0.9, "validation": 0.85},
                       {"depth": None, "train": 1.0, "validation": 0.8}]) == 4


def test_final_test_score(splits):
    assert 0.6 < exp.final_test_score(splits, 5) < 1.0
