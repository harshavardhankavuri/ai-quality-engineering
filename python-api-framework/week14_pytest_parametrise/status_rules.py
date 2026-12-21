"""Code under test for week 14. It is correct: do not edit it."""

import json


def classify(status, time_ms):
    """Return "FAIL" for 5xx, "INVESTIGATE" for slow or 4xx responses, else "PASS".

    Slow means more than 2000 ms. Codes outside 100 to 599 raise ValueError.
    """
    if not 100 <= status <= 599:
        raise ValueError(f"not an HTTP status: {status}")
    if status >= 500:
        return "FAIL"
    if status >= 400 or time_ms > 2000:
        return "INVESTIGATE"
    return "PASS"


def read_statuses(path):
    """Read [{"status": 200, "time_ms": 12}, ...] and return the classifications.

    Corrupt JSON, or JSON that is not a list, raises ValueError naming the file.
    """
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:
        raise ValueError(f"{path.name} is not valid JSON") from error
    if not isinstance(records, list):
        raise ValueError(f"{path.name} must contain a list")
    return [classify(record["status"], record["time_ms"]) for record in records]
