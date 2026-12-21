import pytest

from week67_resilience.exercises import backoff_delay, classify_failure, time_left
from week67_resilience.resilience import FALLBACK, CircuitBreaker, CircuitOpen, answer_with_fallback


@pytest.mark.parametrize("attempt, share, expected", [(0, 1, 1), (3, 1, 8), (3, 0.5, 4), (9, 1, 20), (9, 0, 0)])
def test_backoff_delay(attempt, share, expected):
    assert backoff_delay(attempt, 1, 20, share) == expected


@pytest.mark.parametrize("status, expected", [
    (429, "retry"), (503, "retry"), (500, "fallback"), (501, "fallback"), (400, "fail"), (401, "fail")])
def test_classify_failure(status, expected):
    assert classify_failure({"kind": "http", "status": status}) == expected
    assert classify_failure({"kind": "timeout"}) == "retry"


def test_time_left():
    assert time_left(100, 90, 5) == 10 and time_left(100, 96, 5) == 0 and time_left(100, 120, 5) == 0


class Clock:
    now = 0

    def __call__(self):
        return self.now


def fail(error=TimeoutError):
    def function():
        raise error

    return function


def trip(breaker, times):
    for _ in range(times):
        with pytest.raises(TimeoutError):
            breaker.call(fail())


@pytest.fixture
def clock():
    return Clock()


@pytest.fixture
def breaker(clock):
    return CircuitBreaker(threshold=2, cooldown=30, clock=clock)


def test_breaker_opens_and_stops_calls(breaker):
    trip(breaker, 2)
    calls = []
    with pytest.raises(CircuitOpen):
        breaker.call(lambda: calls.append(1))
    assert breaker.state == "open" and calls == []


def test_success_resets_the_count(breaker):
    trip(breaker, 1)
    assert breaker.call(lambda: "ok") == "ok"
    trip(breaker, 1)
    assert breaker.state == "closed"


def test_breaker_recovers(breaker, clock):
    trip(breaker, 2)
    clock.now = 29
    assert breaker.state == "open"
    clock.now = 30
    assert breaker.state == "half-open"
    assert breaker.call(lambda: "ok") == "ok" and breaker.state == "closed"
    trip(breaker, 1)
    assert breaker.state == "closed"


def test_failed_trial_starts_a_new_cooldown(breaker, clock):
    trip(breaker, 2)
    clock.now = 30
    trip(breaker, 1)
    clock.now = 59
    assert breaker.state == "open"
    clock.now = 60
    assert breaker.state == "half-open"


CHUNKS = [{"id": "r#0", "text": "Refunds take 5 days."}, {"id": "r#1", "text": "Keep the receipt."}]


def ask(generate, breaker, retrieve=lambda q: CHUNKS, **options):
    log, calls = [], []

    def counted(question, chunks):
        calls.append(1)
        return generate()

    result = answer_with_fallback("q", retrieve, counted, breaker, lambda *event: log.append(event), **options)
    return result, len(calls), log


def test_normal_answer(breaker):
    assert ask(lambda: "5 days", breaker) == (
        {"answer": "5 days", "mode": "normal", "sources": ["r#0", "r#1"]}, 1, [])


def test_one_timeout_is_retried(breaker):
    outcomes = iter([TimeoutError, None])

    def generate():
        error = next(outcomes)
        if error:
            raise error
        return "5 days"

    result, calls, log = ask(generate, breaker)
    assert result["mode"] == "normal" and calls == 2 and log == [("generation", "TimeoutError")]


def test_model_outage_shows_passages(breaker):
    result, calls, log = ask(fail(), breaker)
    assert result["mode"] == "search_only" and calls == 2 and len(log) == 2
    assert result["answer"].splitlines()[1:] == ["Refunds take 5 days.", "Keep the receipt."]
    assert result["sources"] == ["r#0", "r#1"]


def test_open_circuit_makes_no_calls(breaker):
    ask(fail(), breaker)
    result, calls, log = ask(fail(), breaker)
    assert result["mode"] == "search_only" and calls == 0 and log == [("generation", "CircuitOpen")]


def test_permanent_error_is_not_retried(breaker):
    result, calls, log = ask(fail(PermissionError), breaker)
    assert result["mode"] == "search_only" and calls == 1 and log == [("generation", "PermissionError")]


def test_retrieval_outage_never_reaches_the_model(breaker):
    def broken(question):
        raise ConnectionError("password=hunter2")

    result, calls, log = ask(lambda: "made up", breaker, retrieve=broken)
    assert result == {"answer": FALLBACK, "mode": "unavailable", "sources": []}
    assert calls == 0 and log == [("retrieval", "ConnectionError")]


def test_no_evidence(breaker):
    result, calls, _ = ask(lambda: "made up", breaker, retrieve=lambda q: [])
    assert result == {"answer": "I don't know.", "mode": "no_evidence", "sources": []} and calls == 0
