"""Week 50 exercises. Each chunk is {"id", "text"}.

Check your work:
    python -m pytest checks/test_week50.py
"""

import re


def build_context(chunks, max_characters):
    """Join chunks as "[id] text" lines, in order, within the limit.

    Include whole chunks only, and stop at the first that does not fit. Return
    (context, list of the included IDs). The newline between lines counts.
    """
    raise NotImplementedError


def extract_citations(answer):
    """Return the cited IDs in order, without repeats.

    A citation looks like [returns.md#0]: it has a "#" and no spaces, so [note] is
    not one.
    """
    raise NotImplementedError


def uncited_sentences(answer):
    """Return the sentences that have no citation.

    Citations come before the full stop: "Refunds take 5 days [returns.md#1]."
    """
    raise NotImplementedError
