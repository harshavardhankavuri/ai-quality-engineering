"""Week 43 exercises: compare an evaluation with its baseline.

Results are dictionaries of {test name: passed}, where passed is True or False.

Check your work:
    python -m pytest checks/test_week43.py
"""


def compare_with_baseline(baseline, current):
    """Return {"regressed", "fixed", "added", "missing"}, each a sorted list of names.

    regressed: passed before and fails now. fixed: failed before and passes now.
    added: only in current. missing: only in the baseline.
    """
    raise NotImplementedError


def may_merge(comparison):
    """Return True if nothing regressed and no test went missing.

    Deleting a failing test must not make the build pass.
    """
    raise NotImplementedError


def failing_tests(results):
    """Return the sorted descriptions of the failed results in a Promptfoo-style list.

    Each result looks like {"success": False, "testCase": {"description": "Refunds"}}.
    Use "unnamed" when there is no description.
    """
    raise NotImplementedError
