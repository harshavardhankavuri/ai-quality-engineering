import pytest

from week05_loops.exercises import (
    count_outcomes,
    countdown,
    failed_positions,
    longest_failure_streak,
    tests_run_before_stop as run_before_stop,  # renamed so pytest does not collect it
)

MIXED = ["PASS", "FAIL", "SKIP", "FAIL", "FAIL", "PASS", "FAIL"]


@pytest.mark.parametrize("outcomes, expected", [(MIXED, (2, 4, 1)), ([], (0, 0, 0))])
def test_count_outcomes(outcomes, expected):
    assert count_outcomes(outcomes) == expected


@pytest.mark.parametrize(
    "outcomes, expected", [(MIXED, [2, 4, 5, 7]), (["PASS"], []), ([], [])]
)
def test_failed_positions(outcomes, expected):
    assert failed_positions(outcomes) == expected


@pytest.mark.parametrize(
    "outcomes, expected",
    [(MIXED, 2), (["FAIL", "FAIL", "FAIL"], 3), (["PASS", "FAIL", "FAIL"], 2),
     (["FAIL", "FAIL", "PASS", "FAIL"], 2), (["PASS", "SKIP"], 0), ([], 0)],
)
def test_longest_failure_streak(outcomes, expected):
    assert longest_failure_streak(outcomes) == expected


@pytest.mark.parametrize(
    "outcomes, limit, expected",
    [(MIXED, 1, 2), (MIXED, 2, 4), (MIXED, 4, 7), (MIXED, 10, 7), ([], 1, 0)],
)
def test_tests_run_before_stop(outcomes, limit, expected):
    assert run_before_stop(outcomes, limit) == expected


@pytest.mark.parametrize("start, expected", [(3, [3, 2, 1]), (1, [1]), (0, []), (-2, [])])
def test_countdown(start, expected):
    assert countdown(start) == expected
