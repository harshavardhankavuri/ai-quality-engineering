"""Phase 1 assessment, part C: build something new.

A flaky test both passes and fails across several runs of the same code.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""


def load_runs(path):
    """Read a JSON file containing a list of runs and return the list.

    Each run is a dictionary mapping test ID to status. A missing file raises
    FileNotFoundError. Corrupt JSON, or JSON that is not a list, raises
    ValueError with the file name in the message.
    """
    raise NotImplementedError


def find_flaky(runs):
    """Return the flaky tests as a list of dictionaries.

    Each is {"id": ..., "passes": ..., "failures": ...}. Ignore "SKIP". A test
    may be missing from some runs. Sort by most failures, then by ID.
    """
    raise NotImplementedError


def render_flaky_report(flaky):
    """Return a report with one line per flaky test, or "No flaky tests found."

    Each line includes the test ID, its passes and its failures.
    """
    raise NotImplementedError
