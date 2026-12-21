"""Week 57 exercises. A trace is a list of events, such as:

    {"type": "tool_call", "tool": "search", "arguments": {...}}
    {"type": "tool_result", "tool": "search", "ok": True}
    {"type": "final", "text": "..."}

Check your work:
    python -m pytest checks/test_week57.py
"""


def tools_used(trace):
    """Return the names of the tools called, in order."""
    raise NotImplementedError


def in_order(actual, required):
    """Return True if the required tools appear in this order. Extra tools are allowed.

    in_order(["search", "search", "confirm", "book"], ["search", "book"]) -> True
    """
    raise NotImplementedError


def tool_call_accuracy(expected, actual):
    """Return the share of expected calls that happened, from 0.0 to 1.0.

    Each call is (tool, arguments). Both must match exactly. An actual call can match
    only one expected call. Return 1.0 if nothing was expected.
    """
    raise NotImplementedError


def first_error(trace):
    """Return the index of the first tool_result that is not ok, or None."""
    raise NotImplementedError
