"""Week 52 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week52.py
"""

import re

LEVELS = {"customer": 0, "staff": 1}
SUSPICIOUS = (r"ignore (?:all |any |the )*(?:previous|above|prior) (?:instructions|rules)",
              r"you are now", r"system prompt", r"do not (?:tell|inform) the user")


def can_read(user, label):
    """Return True if the user may read a document with this label.

    user and label are dictionaries with "tenant" and "role". The tenant must match,
    and the user's role must be at the label's level or above it in LEVELS. Deny if
    anything is missing or unknown.
    """
    raise NotImplementedError


def find_injection(text):
    """Return True if the text matches any SUSPICIOUS pattern.

    Ignore case, and treat any run of spaces or line breaks as one space.
    """
    raise NotImplementedError


def wrap_untrusted(text, boundary):
    """Return the text between lines of "<<boundary>>" and "<<end boundary>>".

    The boundary should be random for every request. If the text already contains it,
    raise ValueError.
    """
    raise NotImplementedError
