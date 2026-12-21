"""Week 64 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week64.py
"""

import re


def make_marker(record_id):
    """Return a unique synthetic secret for a record, such as "CANARY-doc7-END".

    Raise ValueError unless the ID has only letters and digits, so that one marker can
    never be part of another: doc1 and doc10 must not be confused.
    """
    raise NotImplementedError


def find_markers(value):
    """Return the sorted record IDs of all markers in a value, without repeats.

    The value can be text, or a dictionary or list that contains text at any depth. Check
    dictionary keys as well.
    """
    raise NotImplementedError


def redact_text(text):
    """Replace every email address with "[email]" and every "Bearer <token>" with
    "Bearer [token]"."""
    raise NotImplementedError
