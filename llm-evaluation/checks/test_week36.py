import pytest

from week36_quality_model.exercises import find_vague_words, meets_thresholds, release_decision


@pytest.mark.parametrize("definition, expected", [
    ("The answer is GOOD, and reasonable.", ["good", "reasonable"]),
    ("Every goods item in the source appears in the answer", []),
])
def test_find_vague_words(definition, expected):
    assert find_vague_words(definition) == expected


@pytest.mark.parametrize("failures, expected", [
    ([], "release"), (["minor"] * 9, "release"), (["minor", "major"], "review"),
    (["major", "critical"], "block"),
])
def test_release_decision(failures, expected):
    assert release_decision(failures) == expected


def test_unknown_severity_is_rejected():
    with pytest.raises(ValueError):
        release_decision(["critcal"])


def test_meets_thresholds():
    thresholds = {"correct": ("min", 0.9), "latency": ("max", 2), "cost": ("max", 1), "safe": ("min", 1)}
    assert meets_thresholds({"correct": 0.9, "latency": 2.1, "cost": 1}, thresholds) == {
        "correct": True, "latency": False, "cost": True, "safe": False}
