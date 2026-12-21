import pytest

from week03_operators.exercises import (
    duration_parts,
    estimated_minutes,
    result_line,
    should_retry,
    within_range,
)


@pytest.mark.parametrize(
    "seconds, expected",
    [(0, (0, 0, 0)), (59, (0, 0, 59)), (60, (0, 1, 0)), (3599, (0, 59, 59)),
     (3600, (1, 0, 0)), (3725, (1, 2, 5)), (90000, (25, 0, 0))],
)
def test_duration_parts(seconds, expected):
    assert duration_parts(seconds) == expected


@pytest.mark.parametrize(
    "arguments, expected", [((120, 30, 4), 15.0), ((100, 45, 8), 9.4), ((0, 30, 4), 0.0)]
)
def test_estimated_minutes(arguments, expected):
    assert estimated_minutes(*arguments) == expected


@pytest.mark.parametrize(
    "value, expected", [(9, False), (10, True), (15, True), (20, True), (21, False)]
)
def test_within_range_includes_boundaries(value, expected):
    assert within_range(value, 10, 20) is expected


@pytest.mark.parametrize(
    "status, attempts, expected",
    [(503, 0, True), (429, 2, True), (502, 1, True), (504, 1, True),
     (503, 3, False), (503, 4, False), (500, 0, False), (200, 0, False)],
)
def test_should_retry(status, attempts, expected):
    assert should_retry(status, attempts, 3) is expected


def test_result_line():
    assert result_line("Login", "PASS", 120) == "Login                 PASS   120.0 ms"


def test_result_lines_have_equal_length():
    assert len(result_line("Login", "PASS", 5)) == len(result_line("Checkout", "FAIL", 12345.67))
