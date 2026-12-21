"""Week 69 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week69.py
"""


def stale_evidence(evidence, versions):
    """Return the sorted names of suites that were run against different versions.

    evidence maps a suite to {"versions": {...}, ...}. Old evidence says nothing about the
    release you are about to ship.
    """
    raise NotImplementedError


def choose_rollback(history):
    """Return the newest earlier release that was healthy, or None.

    history is a list of {"version", "healthy"}, oldest first. The last item is the
    release that is live now, so never choose it.
    """
    raise NotImplementedError


def has_drifted(baseline, recent, maximum_drop=0.05, minimum_cases=30):
    """Return True, False or None for a possible quality drop in production.

    Both are {"passed", "total"}. Return None if recent has fewer than minimum_cases.
    Return True if the pass rate fell by more than maximum_drop.
    """
    raise NotImplementedError
