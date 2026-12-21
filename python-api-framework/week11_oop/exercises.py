"""Week 11 exercises. Complete the methods.

Check your work:
    python -m pytest checks/test_week11.py
"""


class StatusTally:
    """Counts test statuses."""

    def __init__(self):
        """Start with no counts. Two tallies must never share data."""
        raise NotImplementedError

    def add(self, status):
        """Add one to the count for this status."""
        raise NotImplementedError

    def count(self, status):
        """Return the count for this status, or 0 if it has not been seen."""
        raise NotImplementedError

    def __len__(self):
        """Return the total number of statuses added, so len(tally) works."""
        raise NotImplementedError


class Check:
    """Base class for a response check. Provided: do not change it."""

    def passes(self, response):
        raise NotImplementedError("Subclasses must implement passes()")


class StatusCheck(Check):
    """Passes when response["status"] equals the expected status."""

    def __init__(self, expected):
        raise NotImplementedError

    def passes(self, response):
        raise NotImplementedError


class AllChecks(Check):
    """Passes when every check it holds passes. This is composition."""

    def __init__(self, checks):
        raise NotImplementedError

    def passes(self, response):
        raise NotImplementedError
