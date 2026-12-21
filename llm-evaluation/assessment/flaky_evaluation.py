"""Phase 5 assessment, part C: build something new.

The same evaluation case can pass and fail on different runs. Decide which cases
are stable, which are flaky and which changes are big enough to act on.

runs is a list of runs. Each run maps a case ID to True (passed) or False.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""


def summarise_cases(runs):
    """Return {case ID: {"runs", "pass_rate", "status"}}.

    status: "stable pass" (always passed), "stable fail" (never passed) or "flaky".
    A case may be missing from some runs. One with fewer than 3 runs has the status
    "not enough runs", whatever its results.
    """
    raise NotImplementedError


def compare_versions(before, after, minimum_change=0.3):
    """Compare two lists of runs. Return {"worse": [...], "better": [...], "unclear": [...]}.

    Each is a sorted list of case IDs. worse: the pass rate fell by at least
    minimum_change. better: it rose by at least that. unclear: the case has too few
    runs in either version, or is missing from one. Leave out the other cases.
    """
    raise NotImplementedError


def release_advice(comparison, critical_ids):
    """Return "block", "run again" or "release".

    block: any critical case is worse. run again: any case is worse, or any critical
    case is unclear. Otherwise release.
    """
    raise NotImplementedError
