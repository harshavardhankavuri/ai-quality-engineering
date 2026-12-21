"""Week 6 exercises. Replace each `raise NotImplementedError` with your code.

A case is a tuple: (id, name, status, duration_ms).
None of these functions may change the list passed in.

Check your work:
    python -m pytest checks/test_week06.py
"""


def failed_cases(cases):
    """Return a list of the cases whose status is "FAIL", in their original order."""
    raise NotImplementedError


def slowest_cases(cases, count=5):
    """Return up to `count` cases, slowest first.

    If there are fewer cases than `count`, return all of them.
    """
    raise NotImplementedError


def first_and_last(items):
    """Return a (first, last) tuple, or None when the list is empty."""
    raise NotImplementedError


def split_into_batches(items, size):
    """Split a list into consecutive batches of at most `size` items.

    split_into_batches([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]
    """
    raise NotImplementedError


def with_duration(case, duration_ms):
    """Return a new case tuple with the duration replaced."""
    raise NotImplementedError
