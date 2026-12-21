"""Phase 2 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""


def build_headers(token, extra=None):
    """Return the request headers. Never change the caller's extra dictionary."""
    headers = extra or {}
    headers["Authorization"] = f"Bearer {token}"
    return headers


def call_with_retry(send, attempts=3):
    """Call send() up to `attempts` times, returning the first success.

    Retry only TimeoutError. If every attempt times out, raise the last error.
    """
    for attempt in range(attempts):
        try:
            return send()
        except Exception:
            if attempt == attempts - 1:
                raise


def is_success(status):
    """Return True for any 2xx status."""
    return status == 200 or status == 201


def has_fields(payload, required):
    """Return True if every required field is present. A null value is present."""
    return all(payload.get(field) is not None for field in required)


def describe_request(method, url, headers):
    """Return a log line with the method, URL and header names, but no header values."""
    return f"{method} {url} headers={headers}"


def find_by_status(db, status):
    """Return the case IDs with this status, for any status text."""
    return [row[0] for row in db.execute(f"SELECT id FROM results WHERE status = '{status}'")]
