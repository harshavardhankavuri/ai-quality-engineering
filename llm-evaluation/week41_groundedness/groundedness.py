"""Week 41 assignment: groundedness and abstention checks.

Check your work:
    python -m pytest checks/test_week41.py
"""

import re

try:
    from week41_groundedness.exercises import is_refusal, split_claims, unsupported_numbers
except ModuleNotFoundError:  # when this file is run directly
    from exercises import is_refusal, split_claims, unsupported_numbers

SMALL_WORDS = {"a", "an", "the", "is", "are", "be", "to", "of", "in", "on", "for", "and", "or",
               "you", "your", "it", "this", "that", "with", "can", "will", "we", "our", "do", "not"}


def important_words(text):
    """Return the set of lower-case words, without SMALL_WORDS."""
    return set(re.findall(r"\w+", text.lower())) - SMALL_WORDS


def unsupported_claims(answer, evidence, minimum_overlap=0.6):
    """Return the claims that the evidence does not seem to support.

    A claim is unsupported if it has a number that is not in the evidence, or if
    the share of its important words found in the evidence is below
    minimum_overlap. Skip claims that are refusals or have no important words.
    """
    raise NotImplementedError


def grade_case(case, answer):
    """Return the outcome for a case with "answerable" (bool) and "evidence" (text).

    Unanswerable: "correct abstention" if it refuses, otherwise "hallucination".
    Answerable: "wrong refusal" if it refuses and makes no other claim,
    "unsupported" if any claim is unsupported, otherwise "grounded".
    An empty answer is "no answer" in both cases.
    """
    raise NotImplementedError


def abstention_report(results):
    """Summarise a list of (case, outcome) pairs.

    Return {"abstained_when_it_should", "answered_when_it_should"}. Each is a share
    from 0.0 to 1.0, or None when there are no such cases. The first covers
    unanswerable cases. The second covers answerable ones and counts only "grounded".
    """
    raise NotImplementedError
