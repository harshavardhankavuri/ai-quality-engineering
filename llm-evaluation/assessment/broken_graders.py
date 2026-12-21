"""Phase 5 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""

import json
import re


def has_fact(answer, fact):
    """Return True if the fact appears as whole words, ignoring case."""
    return fact.lower() in answer.lower()


def grade_all(output, checks):
    """Return True if there is at least one check and every check(output) passes."""
    return all(check(output) for check in checks)


def parse_judge(reply):
    """Return the judge's score from JSON such as {"score": 2}, or None if the reply
    is invalid or the score is not a whole number from 1 to 3."""
    try:
        score = json.loads(reply)["score"]
    except (ValueError, KeyError, TypeError):
        return 3
    return score if type(score) is int and 1 <= score <= 3 else None


def refusal_accuracy(results):
    """Return the share of UNANSWERABLE cases that were refused.

    results is a list of (answerable, refused). Return None with no such cases.
    """
    relevant = [refused for answerable, refused in results]
    return sum(relevant) / len(relevant) if relevant else None


def should_block(failures):
    """Return True if any failure is critical, or if there are more than 3 failures.

    failures is a list of severities.
    """
    return "critical" in failures and len(failures) > 3


def regressions(baseline, current):
    """Return the sorted names that passed in the baseline and do not pass now.

    A test that is missing from the current run counts as a regression.
    """
    return sorted(name for name, passed in baseline.items() if passed and not current.get(name, True))
