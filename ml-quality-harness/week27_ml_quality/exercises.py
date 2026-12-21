"""Week 27 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week27.py
"""


def fingerprint(data):
    """Return the SHA-256 hex digest of JSON-ready data.

    Dictionaries with the same content in a different key order must match.
    """
    raise NotImplementedError


def failed_thresholds(metrics, minimums):
    """Return the sorted metric names that are below their minimum or missing.

    failed_thresholds({"f1": 0.7}, {"f1": 0.8, "recall": 0.5}) -> ["f1", "recall"]
    """
    raise NotImplementedError


def population_stability_index(expected, actual):
    """Measure drift between two lists of bucket shares.

    Add up (actual - expected) * ln(actual / expected) for each bucket. Replace
    any share below 0.0001 with 0.0001 first. 0 means no change; above about 0.2
    is often treated as a sign to investigate.
    """
    raise NotImplementedError
