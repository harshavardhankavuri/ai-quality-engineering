"""Week 39 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week39.py
"""

import re


def words(text):
    """Return the lower-case words and numbers in the text."""
    return re.findall(r"\w+", text.lower())


def token_f1(reference, answer):
    """Return the F1 score of the words shared by two texts, from 0.0 to 1.0.

    Count repeated words. precision = shared / words in the answer, and
    recall = shared / words in the reference. Return 0.0 if nothing is shared.
    """
    raise NotImplementedError


def compare_with_humans(human, grader):
    """Compare two lists of True/False. Return "agreement", "false_pass", "false_fail".

    agreement is a share from 0.0 to 1.0. A false pass is where the grader passed
    an answer that people failed. The other two values are counts.
    """
    raise NotImplementedError
