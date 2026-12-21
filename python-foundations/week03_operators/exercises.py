"""Week 3 exercises. Replace each `raise NotImplementedError` with your code.

All of these can be solved with operators alone; you do not need `if`.

Check your work:
    python -m pytest checks/test_week03.py
"""


def duration_parts(total_seconds):
    """Split whole seconds into a (hours, minutes, seconds) tuple.

    duration_parts(3725) -> (1, 2, 5)
    """
    raise NotImplementedError


def estimated_minutes(test_count, average_seconds, workers):
    """Return the estimated suite duration in minutes, rounded to 1 decimal place.

    Assume the work is shared evenly between workers.
    estimated_minutes(120, 30, 4) -> 15.0
    """
    raise NotImplementedError


def within_range(value, minimum, maximum):
    """Return True when value is between minimum and maximum, including both ends."""
    raise NotImplementedError


def should_retry(status_code, attempts, max_attempts):
    """Return True when the status is 429, 502, 503 or 504 AND attempts remain.

    `attempts` is the number already made, so 3 of 3 means none remain.
    """
    raise NotImplementedError


def result_line(name, status, duration_ms):
    """Return one aligned report line built with an f-string.

    name: left-aligned, 20 wide. status: right-aligned, 6 wide.
    duration: right-aligned, 8 wide, 1 decimal place, followed by " ms".
    result_line("Login", "PASS", 120) -> "Login                 PASS   120.0 ms"
    """
    raise NotImplementedError
