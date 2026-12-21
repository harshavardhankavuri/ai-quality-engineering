"""Week 5 exercises. Replace each `raise NotImplementedError` with your code.

Use loops here, not shortcuts such as list.count(): loops are what is assessed.

Check your work:
    python -m pytest checks/test_week05.py
"""


def count_outcomes(outcomes):
    """Return a (passed, failed, skipped) tuple of counts."""
    raise NotImplementedError


def failed_positions(outcomes):
    """Return a list of the positions of every "FAIL", counting from 1.

    failed_positions(["PASS", "FAIL", "FAIL"]) -> [2, 3]
    """
    raise NotImplementedError


def longest_failure_streak(outcomes):
    """Return the length of the longest run of consecutive "FAIL" outcomes."""
    raise NotImplementedError


def tests_run_before_stop(outcomes, max_failures):
    """Return how many tests run when the suite stops at max_failures failures.

    Include the failure that triggers the stop. If the limit is never reached,
    every test runs. max_failures is always 1 or more.
    """
    raise NotImplementedError


def countdown(start):
    """Return a list counting down from start to 1, built with a while loop.

    countdown(3) -> [3, 2, 1]. Zero or a negative start returns [].
    """
    raise NotImplementedError
