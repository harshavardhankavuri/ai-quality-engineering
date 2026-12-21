"""Week 38 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week38.py
"""

import re


def normalise(text):
    """Lower-case the text, trim it, collapse spaces and remove a final . ! or ?"""
    raise NotImplementedError


def contains_term(text, term):
    """Return True if the term appears as whole words, ignoring case.

    contains_term("130 days", "30 days") -> False
    The term may contain special characters, such as "C++" or "£30".
    """
    raise NotImplementedError


def within_tolerance(text, expected, tolerance):
    """Return True if any number in the text is within tolerance of expected.

    Numbers may have commas and decimals, such as "1,250.50".
    """
    raise NotImplementedError
