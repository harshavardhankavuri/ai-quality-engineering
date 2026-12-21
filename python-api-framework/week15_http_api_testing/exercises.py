"""Week 15 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week15.py
"""


def status_family(status):
    """Return "success" (2xx), "redirect" (3xx), "client error" (4xx) or
    "server error" (5xx). Return "other" for anything else."""
    raise NotImplementedError


def should_retry(method, status):
    """Return True when it is safe and useful to retry a request.

    Useful: status 429, 502, 503 or 504. Safe: GET, HEAD, PUT or DELETE.
    The method may be in any case.
    """
    raise NotImplementedError


def clean_params(params):
    """Return a copy without None values, with booleans as "true" or "false".

    clean_params({"q": "a", "page": None, "active": True}) -> {"q": "a", "active": "true"}
    """
    raise NotImplementedError
