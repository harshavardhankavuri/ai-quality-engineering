import pytest

from week06_lists_tuples.exercises import (
    failed_cases,
    first_and_last,
    slowest_cases,
    split_into_batches,
    with_duration,
)

A = ("TC-1", "Login", "PASS", 300)
B = ("TC-2", "Search", "FAIL", 900)
C = ("TC-3", "Basket", "FAIL", 100)
D = ("TC-4", "Checkout", "SKIP", 0)


def test_failed_cases():
    assert failed_cases([A, B, C, D]) == [B, C]


def test_failed_cases_with_empty_list():
    assert failed_cases([]) == []


@pytest.mark.parametrize("count, expected", [(0, []), (2, [B, A]), (10, [B, A, C, D])])
def test_slowest_cases(count, expected):
    assert slowest_cases([A, B, C, D], count) == expected


def test_slowest_cases_returns_five_by_default():
    assert len(slowest_cases([A, B, C, D, A, B])) == 5


def test_slowest_cases_does_not_change_input():
    cases = [A, B, C, D]
    slowest_cases(cases, 2)
    assert cases == [A, B, C, D], "slowest_cases changed the caller's list"


@pytest.mark.parametrize("items, expected", [([1, 2, 3], (1, 3)), ([1], (1, 1)), ([], None)])
def test_first_and_last(items, expected):
    assert first_and_last(items) == expected


@pytest.mark.parametrize(
    "items, size, expected",
    [([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]), ([1, 2], 2, [[1, 2]]),
     ([1], 5, [[1]]), ([], 3, [])],
)
def test_split_into_batches(items, size, expected):
    assert split_into_batches(items, size) == expected


def test_with_duration_returns_new_tuple():
    updated = with_duration(A, 999)
    assert updated == ("TC-1", "Login", "PASS", 999)
    assert type(updated) is tuple
    assert A[3] == 300
