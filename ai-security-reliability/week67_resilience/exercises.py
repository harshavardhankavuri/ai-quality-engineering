"""Week 67 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week67.py
"""


def backoff_delay(attempt, base, maximum, random_share):
    """Return a delay with full jitter. attempt counts from 0.

    The limit is base * 2 ** attempt, but never more than maximum. Return
    random_share * limit, where random_share is a number from 0 to 1.
    """
    raise NotImplementedError


def classify_failure(error):
    """Return "retry", "fallback" or "fail" for an error dictionary.

    error is {"kind": "timeout"} or {"kind": "http", "status": ...}.
    timeout, 429, 502, 503 and 504 -> "retry"
    other 5xx -> "fallback"
    other statuses, such as 400 or 401 -> "fail": our request is wrong, and a fallback
      would hide the defect
    """
    raise NotImplementedError


def time_left(deadline, now, minimum):
    """Return the seconds left before the deadline, or 0 if less than minimum is left.

    Do not start a call that cannot finish in time.
    """
    raise NotImplementedError
