import sqlite3

import pytest

from assessment.broken_client import (
    build_headers,
    call_with_retry,
    describe_request,
    find_by_status,
    has_fields,
    is_success,
)


def test_build_headers():
    extra = {"Accept": "application/json"}
    assert build_headers("t", extra) == {"Accept": "application/json", "Authorization": "Bearer t"}
    assert extra == {"Accept": "application/json"}


def scripted(*outcomes):
    calls = []

    def send():
        outcome = outcomes[len(calls)]
        calls.append(outcome)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    return send, calls


def test_retry_after_timeout():
    send, calls = scripted(TimeoutError(), "ok")
    assert call_with_retry(send) == "ok" and len(calls) == 2


def test_retry_stops():
    send, calls = scripted(*[TimeoutError()] * 3)
    with pytest.raises(TimeoutError):
        call_with_retry(send)
    assert len(calls) == 3


def test_other_errors_are_not_retried():
    send, calls = scripted(ValueError("bad request"), "ok")
    with pytest.raises(ValueError):
        call_with_retry(send)
    assert len(calls) == 1


@pytest.mark.parametrize("status, expected", [(200, True), (204, True), (299, True), (199, False), (300, False)])
def test_is_success(status, expected):
    assert is_success(status) is expected


def test_has_fields():
    assert has_fields({"id": 1, "note": None}, ["id", "note"]) is True
    assert has_fields({"id": 1}, ["id", "note"]) is False


def test_describe_request_hides_values():
    line = describe_request("GET", "/users", {"Authorization": "Bearer s3cret"})
    assert "GET" in line and "/users" in line and "Authorization" in line
    assert "s3cret" not in line


def test_find_by_status():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE results (id TEXT, status TEXT)")
    db.execute("INSERT INTO results VALUES ('A', 'PASS')")
    assert find_by_status(db, "PASS") == ["A"]
    assert find_by_status(db, "x' OR '1'='1") == []
