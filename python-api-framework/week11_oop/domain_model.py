"""Week 11 assignment: a small domain model for API tests.

The fields are given. Add the validation, methods and properties.

Check your work:
    python -m pytest checks/test_week11.py
"""

from dataclasses import dataclass, field

VALID_STATUSES = ("PASS", "FAIL", "SKIP")


@dataclass(frozen=True)
class ApiCase:
    """An API test case. It cannot be changed after it is created."""

    id: str
    method: str
    path: str
    expected_status: int = 200

    def __post_init__(self):
        """Raise ValueError if id is empty or path does not start with "/"."""
        raise NotImplementedError


@dataclass(frozen=True)
class CaseResult:
    """The outcome of running one case."""

    case: ApiCase
    status: str
    duration_ms: int

    def __post_init__(self):
        """Raise ValueError for an unknown status or a negative duration."""
        raise NotImplementedError


@dataclass
class ApiRun:
    """A named collection of results."""

    name: str
    results: list = field(default_factory=list)

    def add(self, result):
        """Add a result. Raise ValueError if the run already has that case ID."""
        raise NotImplementedError

    @property
    def pass_rate(self):
        """Return the percentage passed, to 1 decimal place. Skipped cases do not count.

        Return 0.0 when nothing was executed.
        """
        raise NotImplementedError

    def failures(self):
        """Return the failed ApiCase objects, in order."""
        raise NotImplementedError
