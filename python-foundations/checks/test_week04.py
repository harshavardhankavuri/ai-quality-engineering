import pytest

from week04_conditions.exercises import (
    display_name,
    login_outcome,
    release_decision,
    status_family,
)


@pytest.mark.parametrize(
    "code, expected",
    [(199, "UNKNOWN"), (200, "SUCCESS"), (299, "SUCCESS"), (300, "REDIRECT"),
     (399, "REDIRECT"), (400, "CLIENT_ERROR"), (499, "CLIENT_ERROR"),
     (500, "SERVER_ERROR"), (599, "SERVER_ERROR"), (600, "UNKNOWN"), (-1, "UNKNOWN")],
)
def test_status_family(code, expected):
    assert status_family(code) == expected


@pytest.mark.parametrize(
    "name, expected",
    [("Login", "Login"), ("  Login ", "Login"), ("", "unnamed test"),
     ("   ", "unnamed test"), (None, "unnamed test")],
)
def test_display_name(name, expected):
    assert display_name(name) == expected


@pytest.mark.parametrize(
    "critical, rate, expected",
    [(0, 100, "GO"), (0, 98, "GO"), (0, 97.9, "REVIEW"), (0, 90, "REVIEW"),
     (0, 89.9, "NO-GO"), (1, 100, "NO-GO"), (1, 50, "NO-GO")],
)
def test_release_decision(critical, rate, expected):
    assert release_decision(critical, rate) == expected


@pytest.mark.parametrize(
    "exists, correct, locked, expected",
    [(True, True, False, "SUCCESS"), (True, False, False, "INVALID"),
     (True, True, True, "LOCKED"), (True, False, True, "LOCKED"),
     (False, False, False, "INVALID"), (False, False, True, "INVALID")],
)
def test_login_outcome(exists, correct, locked, expected):
    assert login_outcome(exists, correct, locked) == expected
