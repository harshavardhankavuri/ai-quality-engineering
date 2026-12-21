"""Week 4 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week04.py
"""


def status_family(status_code):
    """Return the family of an HTTP status code.

    200-299 "SUCCESS", 300-399 "REDIRECT", 400-499 "CLIENT_ERROR",
    500-599 "SERVER_ERROR", anything else "UNKNOWN".
    """
    raise NotImplementedError


def display_name(name):
    """Return the name without surrounding spaces, or "unnamed test".

    None, "" and "   " all count as missing.
    """
    raise NotImplementedError


def release_decision(critical_failures, pass_rate):
    """Return "GO", "REVIEW" or "NO-GO".

    NO-GO:  any critical failure, or a pass rate below 90
    GO:     no critical failures and a pass rate of 98 or more
    REVIEW: everything else
    """
    raise NotImplementedError


def login_outcome(user_exists, password_correct, locked):
    """Return the expected outcome of a login attempt.

    Unknown user -> "INVALID"    Locked user (any password) -> "LOCKED"
    Wrong password -> "INVALID"  Otherwise -> "SUCCESS"
    """
    raise NotImplementedError
