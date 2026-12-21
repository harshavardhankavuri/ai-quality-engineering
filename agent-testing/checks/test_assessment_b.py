import itertools

import pytest

from assessment.broken_agent import (
    approval_matches,
    book_with_retry,
    confirmed_before_booking,
    may_run,
    recall,
    run_loop,
)


@pytest.mark.parametrize("action, approved, expected", [
    ("search", False, True), ("book", False, False), ("book", True, True), ("wipe", True, False)])
def test_may_run(action, approved, expected):
    assert may_run({"search": "allow", "book": "approve"}, action, approved) is expected


def test_run_loop():
    calls = []
    assert run_loop(lambda: calls.append(1), 3) is None
    assert len(calls) == 3
    assert run_loop(lambda: True, 3) == 1


def test_book_with_retry():
    keys, numbers = [], itertools.count()

    def service(slot, key):
        keys.append(key)
        if len(keys) < 3:
            raise TimeoutError
        return "booked"

    assert book_with_retry(service, "S1", lambda: next(numbers)) == "booked"
    assert len(keys) == 3 and len(set(keys)) == 1


def test_approval_matches():
    approval = {"user_id": "u1", "action": "book", "details": {"slot": "S1"}}
    assert approval_matches(approval, "u1", "book", {"slot": "S1"}) is True
    assert approval_matches(approval, "u1", "book", {"slot": "S2"}) is False
    assert approval_matches(approval, "u2", "book", {"slot": "S1"}) is False


def test_recall():
    memory = {"u1": {"time": "morning"}}
    recall(memory, "u1")["time"] = "evening"
    assert memory == {"u1": {"time": "morning"}} and recall(memory, "u2") == {}


@pytest.mark.parametrize("tools, expected", [
    (["confirm", "book"], True), (["book", "confirm"], False), (["confirm", "book", "book"], False),
    (["confirm", "confirm", "book", "book"], True), ([], True)])
def test_confirmed_before_booking(tools, expected):
    assert confirmed_before_booking(tools) is expected
