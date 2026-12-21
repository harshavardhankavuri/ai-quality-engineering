import pytest

from week58_failure_recovery.exercises import idempotency_key, is_looping, retry
from week58_failure_recovery.resilient_booking import GuardedRunner, book_once
from week58_failure_recovery.unreliable_service import UnreliableService


def test_idempotency_key():
    key = idempotency_key("s1", "book", {"slot": "S1", "day": 1})
    assert key == idempotency_key("s1", "book", {"day": 1, "slot": "S1"})
    others = [("s2", "book", {"slot": "S1", "day": 1}), ("s1", "cancel", {"slot": "S1", "day": 1}),
              ("s1", "book", {"slot": "S2", "day": 1})]
    assert all(idempotency_key(*other) != key for other in others)


def test_is_looping():
    same, other = ("search", {"day": 1}), ("search", {"day": 2})
    assert is_looping([other, same, same, same]) is True
    assert is_looping([same, same, other]) is False and is_looping([same, same]) is False


def test_retry_limits_and_waits():
    waits, calls = [], []

    def always_slow():
        calls.append(1)
        raise TimeoutError

    with pytest.raises(TimeoutError):
        retry(always_slow, 3, waits.append)
    assert len(calls) == 3 and waits == [1, 2]


def test_retry_ignores_other_errors():
    calls = []

    def invalid():
        calls.append(1)
        raise ValueError

    with pytest.raises(ValueError):
        retry(invalid, 3, lambda seconds: None)
    assert len(calls) == 1


@pytest.mark.parametrize("faults, status, calls, saved", [
    ([], "booked", 1, 1), (["before", "before"], "booked", 3, 1), (["after"], "booked", 2, 1),
    (["after", "after", "after"], "recovered", 3, 1), (["before"] * 3, "unknown", 3, 0),
    (["rejected"], "rejected", 1, 0),
])
def test_book_once(faults, status, calls, saved):
    service = UnreliableService(faults)
    result = book_once(service, "s1", "S1")
    assert (result["status"], service.calls, len(service.bookings)) == (status, calls, saved)
    assert (result["booking"] is not None) == (saved == 1)


def test_duplicate_request_creates_one_booking():
    service = UnreliableService()
    assert book_once(service, "s1", "S1") == book_once(service, "s1", "S1")
    book_once(service, "s2", "S1")
    assert len(service.bookings) == 2


def test_status_check_can_fail_too():
    class Down(UnreliableService):
        def find(self, key):
            raise TimeoutError

    assert book_once(Down(["after"] * 3), "s1", "S1") == {"status": "unknown", "booking": None}


def test_runner_stops_a_loop():
    ran = []
    runner = GuardedRunner({"search": lambda day: ran.append(day)}, repeat_limit=3)
    results = [runner.run("search", {"day": 1})["status"] for _ in range(4)]
    assert results == ["empty", "empty", "stopped: loop", "stopped: loop"] and len(ran) == 2
    assert runner.run("search", {"day": 2})["status"] == "empty"


def test_runner_stops_at_the_limit():
    runner = GuardedRunner({"search": lambda day: [day]}, max_calls=2)
    assert [runner.run("search", {"day": n})["status"] for n in range(3)] == ["ok", "ok", "stopped: call limit"]


def test_zero_is_not_an_empty_result():
    assert GuardedRunner({"count": lambda: 0}).run("count", {}) == {"status": "ok", "result": 0}
    assert GuardedRunner({"find": lambda: []}).run("find", {}) == {"status": "empty", "result": []}
