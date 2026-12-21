"""Week 12 debugging practice. Each function contains one defect.

Set a breakpoint, step through and find the root cause before you change code.

Check your work:
    python -m pytest checks/test_week12.py
"""


def merge_settings(defaults, overrides):
    """Return defaults updated with overrides, without changing either input."""
    merged = defaults
    merged.update(overrides)
    return merged


def first_failure(results):
    """Return the ID of the first failed result, or None if nothing failed."""
    for result in results:
        if result["status"] == "FAIL":
            return result["id"]
        return None


def total_duration(results):
    """Return the sum of duration_ms, where a missing duration counts as 0.

    An invalid duration, such as "fast", must raise an error.
    """
    total = 0
    for result in results:
        try:
            total += int(result["duration_ms"])
        except Exception:
            pass
    return total
