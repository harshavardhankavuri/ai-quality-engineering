"""Week 13 exercises: how pytest finds and reports tests.

Check your work:
    python -m pytest checks/test_week13.py
"""


def is_test_file(filename):
    """Return True if pytest collects this file name by default.

    The default patterns are test_*.py and *_test.py.
    """
    raise NotImplementedError


def is_collected(name, kind):
    """Return True if pytest collects this name. kind is "function" or "class".

    Functions start with "test". Classes start with "Test".
    """
    raise NotImplementedError


def parse_summary(line):
    """Turn pytest's last line into a dictionary of counts.

    parse_summary("== 1 failed, 4 passed in 0.12s ==") -> {"failed": 1, "passed": 4}
    """
    raise NotImplementedError
