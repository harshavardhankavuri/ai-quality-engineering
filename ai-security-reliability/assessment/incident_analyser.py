"""Phase 8 assessment, part C: build something new.

Something went wrong in production. Use the request records to find when it started, what
changed and what to do next.

Each record is {"at": minute, "ok": bool, "latency_ms", "versions": {...}}, in any order.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""


def bad_minutes(records, max_error_rate=0.1, max_latency_ms=3000, min_requests=3):
    """Return the sorted minutes that were bad.

    A minute is bad if its share of failed requests is above max_error_rate, or its
    slowest successful request is above max_latency_ms. Ignore minutes with fewer than
    min_requests requests.
    """
    raise NotImplementedError


def find_incident(minutes, max_gap=1):
    """Return (first, last) for the LONGEST incident, or None if there are no bad minutes.

    minutes is a sorted list. Bad minutes belong to the same incident if at most max_gap
    good minutes lie between them. The length is last - first. If tied, take the earliest.
    """
    raise NotImplementedError


def suspects(records, start):
    """Return {component: (old, new)} for each version that changed at the start.

    Compare the last record before minute `start` with the first record at or after it. A
    component that is in only one of them has None on the other side. Return {} if there
    is no record on one of the sides.
    """
    raise NotImplementedError


def recommend(records):
    """Return {"incident", "suspects", "action"}.

    action: "none" without an incident. "roll back" if exactly one component changed.
    "isolate the change" if several did. "check dependencies" if nothing changed.
    Use the default limits. suspects is {} without an incident.
    """
    raise NotImplementedError
