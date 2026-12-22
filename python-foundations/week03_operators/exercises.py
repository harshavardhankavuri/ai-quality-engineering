"""Week 3 exercises. Replace each `raise NotImplementedError` with your code.

All of these can be solved with operators alone; you do not need `if`.

Check your work:
    python -m pytest checks/test_week03.py
"""


def duration_parts(total_seconds):
    """Split whole seconds into a (hours, minutes, seconds) tuple.

    duration_parts(3725) -> (1, 2, 5)
    """
    total_minutes = total_seconds//60;
    return (total_minutes//60, total_minutes%60, total_seconds%60)


def estimated_minutes(test_count, average_seconds, workers):
    """Return the estimated suite duration in minutes, rounded to 1 decimal place.

    Assume the work is shared evenly between workers.
    estimated_minutes(120, 30, 4) -> 15.0
    """
    total_seconds = (test_count / workers) * average_seconds
    return round(total_seconds / 60, 1)


def within_range(value, minimum, maximum):
    """Return True when value is between minimum and maximum, including both ends."""
    return value>= minimum and value <= maximum


def should_retry(status_code, attempts, max_attempts):
    """Return True when the status is 429, 502, 503 or 504 AND attempts remain.

    `attempts` is the number already made, so 3 of 3 means none remain.
    """
    return status_code in (429, 502, 503 , 504) and (max_attempts - attempts) >0


def result_line(name, status, duration_ms):
    """Return one aligned report line built with an f-string.

    name: left-aligned, 20 wide. status: right-aligned, 6 wide.
    duration: right-aligned, 8 wide, 1 decimal place, followed by " ms".
    result_line("Login", "PASS", 120) -> "Login                 PASS   120.0 ms"
    """
    return f"{name:<20}{status:>6}{duration_ms:>8.1f} ms"
