"""Week 41 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week41.py
"""

import re

REFUSALS = ("i don't know", "i do not know", "not in the provided", "cannot find", "can't find",
            "no information")


def split_claims(answer):
    """Split an answer into sentences, without the final punctuation.

    Split after . ! or ? followed by a space, so "Version 2.5 works." stays whole.
    """
    raise NotImplementedError


def is_refusal(answer):
    """Return True if the answer contains any of the REFUSALS.

    Ignore case, and treat a curly apostrophe as a straight one.
    """
    raise NotImplementedError


def unsupported_numbers(answer, evidence):
    """Return the numbers in the answer that do not appear in the evidence, in order.

    unsupported_numbers("5 to 10 days", "within 10 days") -> ["5"]
    """
    raise NotImplementedError
