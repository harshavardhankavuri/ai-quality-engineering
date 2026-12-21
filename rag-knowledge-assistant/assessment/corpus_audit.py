"""Phase 6 assessment, part C: build something new.

Many wrong answers start with a bad corpus. Find the problems before they reach users.

Each document is {"source", "topic", "text", "updated" (YYYY-MM-DD), "role"}.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""

import re
from datetime import date

ROLES = ("customer", "staff")
FIELDS = ("source", "topic", "text", "updated", "role")


def check_document(document, today, max_age_days=365):
    """Return a sorted list of problem codes for one document.

    "missing:<field>" for each of FIELDS that is absent or empty
    "unknown role" if the role is present but not in ROLES
    "invalid date" if updated is not a real date in YYYY-MM-DD form
    "future date" if it is after today
    "stale" if it is more than max_age_days old
    today is a datetime.date.
    """
    raise NotImplementedError


def find_conflicts(documents):
    """Find documents on the same topic that state different numbers for the same unit.

    A fact is a number followed by a word, such as "30 days" or "6 pounds". Ignore
    case, and treat "day" and "days" as the same unit by removing one final "s".
    Return a sorted list of {"topic", "unit", "values", "sources"}, where values
    (numbers as text) and sources are sorted. Report a unit only if two different
    documents disagree: different numbers inside one document are not a conflict.
    """
    raise NotImplementedError


def audit(documents, today):
    """Return {"ready": bool, "problems": {source: [...]}, "conflicts": [...]}.

    problems lists only documents that have some. Use "unknown" as the source if it is
    missing. Look for conflicts only among documents that have no problems. ready is
    True if there are documents, no problems and no conflicts.
    """
    raise NotImplementedError
