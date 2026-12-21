"""Week 36 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week36.py
"""

VAGUE_WORDS = ("good", "nice", "appropriate", "reasonable", "better", "quickly")


def find_vague_words(definition):
    """Return the VAGUE_WORDS used in a metric definition, in VAGUE_WORDS order.

    Ignore case and match whole words only: "goods" is not "good".
    """
    raise NotImplementedError


def release_decision(failures):
    """Return "block", "review" or "release" for a list of failure severities.

    Any "critical" blocks. Any "major" needs review. Otherwise release. An unknown
    severity raises ValueError, so that a typing mistake cannot approve a release.
    """
    raise NotImplementedError


def meets_thresholds(results, thresholds):
    """Return {dimension: True or False} for every dimension in thresholds.

    thresholds maps a dimension to ("min", value) or ("max", value). A result equal
    to the limit passes. A dimension with no result fails.
    """
    raise NotImplementedError
