import pytest

from week19_ai_ml_map.exercises import accuracy, learn_threshold, rule_label


@pytest.mark.parametrize("time_ms, expected", [(0, "ok"), (1000, "ok"), (1001, "slow")])
def test_rule_label(time_ms, expected):
    assert rule_label(time_ms) == expected


def test_accuracy():
    assert accuracy(["a", "b", "a", "a"], ["a", "b", "b", "a"]) == 0.75


@pytest.mark.parametrize("predicted, actual", [([], []), (["a"], ["a", "b"])])
def test_accuracy_rejects_bad_input(predicted, actual):
    with pytest.raises(ValueError):
        accuracy(predicted, actual)


def test_learned_threshold_follows_the_data():
    assert learn_threshold([100, 200, 300, 400], ["ok", "ok", "slow", "slow"]) == 200
    assert learn_threshold([100, 200, 300, 400], ["ok", "slow", "slow", "slow"]) == 100


def test_learned_threshold_copes_with_a_noisy_label():
    assert learn_threshold([1, 2, 3, 4, 5, 6], ["ok", "slow", "ok", "slow", "slow", "slow"]) == 1
