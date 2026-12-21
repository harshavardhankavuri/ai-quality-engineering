"""Week 58 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week58.py
"""

import json


def idempotency_key(session_id, action, arguments):
    """Return the same text for the same request, and different text for a different one.

    The order of the arguments must not matter. The session is part of the request, so
    two users who book the same slot get different keys.
    """
    raise NotImplementedError


def is_looping(calls, limit=3):
    """Return True if the last `limit` calls are identical.

    Each call is (tool, arguments). Asking the same question again and again means that
    the agent is stuck.
    """
    raise NotImplementedError


def retry(function, attempts, sleep, base=1):
    """Call function() and return its result, with at most `attempts` calls.

    Retry only TimeoutError. Sleep base, 2 * base, 4 * base... between tries, and not
    after the last one. Raise the last TimeoutError if every attempt fails.
    """
    raise NotImplementedError
