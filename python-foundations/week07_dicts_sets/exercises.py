"""Week 7 exercises. Replace each `raise NotImplementedError` with your code.

A case is a dictionary. Every case has an "id"; any other key may be missing.

Check your work:
    python -m pytest checks/test_week07.py
"""


def response_time(case):
    """Return case["response"]["time_ms"], or None if either key is missing."""
    raise NotImplementedError


def unique_by_id(cases):
    """Return the cases without duplicate IDs, keeping the first of each in order."""
    raise NotImplementedError


def group_ids_by_status(cases):
    """Return a dictionary mapping each status to a list of test IDs.

    Cases with no status are grouped under "UNKNOWN".
    """
    raise NotImplementedError


def compare_runs(previous, current):
    """Compare the test IDs in two runs.

    Return {"added": [...], "removed": [...], "common": [...]}, each list sorted.
    "added" means only in the current run; "removed" means only in the previous run.
    """
    raise NotImplementedError


def newly_failing(previous, current):
    """Return the sorted IDs that were "PASS" before and are "FAIL" now."""
    raise NotImplementedError
