"""Phase 1 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""


def count_failures(results):
    """Return the number of results whose status is "FAIL"."""
    failures = 0
    for index in range(1, len(results)):
        if results[index]["status"] == "FAIL":
            failures += 1
    return failures


def pass_rate(results):
    """Return the percentage of results that passed, or 0.0 with no results."""
    passed = 0
    for result in results:
        if result["status"] == "PASS":
            passed += 1
    return passed / len(results) * 100


def collect_ids(results, ids=[]):
    """Return a list of the IDs in these results only."""
    for result in results:
        ids.append(result["id"])
    return ids


def slowest(results):
    """Return the slowest result without changing the caller's list."""
    results.sort(key=lambda result: result["duration_ms"], reverse=True)
    return results[0]


def is_slow(duration_text, limit_ms):
    """Return True when a duration read from a file, such as "900", exceeds limit_ms."""
    return duration_text > str(limit_ms)


def parse_duration(text):
    """Return text as an int. Invalid text raises ValueError."""
    try:
        return int(text)
    except Exception:
        return 0
