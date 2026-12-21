"""Week 37 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week37.py
"""

import re


def count_by(cases, field):
    """Return {value: number of cases} for a field."""
    raise NotImplementedError


def find_near_duplicates(cases):
    """Return sorted (ID, ID) pairs whose inputs have the same words.

    Ignore case, punctuation, word order and repeated words. Each pair is sorted.
    """
    raise NotImplementedError


def find_sensitive_text(text):
    """Return the sorted kinds of sensitive data that appear in the text.

    "email": something like name@domain.tld, unless the domain is example.com,
             example.org or ends in .test (these are reserved for testing)
    "card": 13 to 16 digits in a row, where spaces or hyphens between digits are allowed
    """
    raise NotImplementedError
