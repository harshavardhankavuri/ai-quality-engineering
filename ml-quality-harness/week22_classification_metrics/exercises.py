"""Week 22 exercises: metrics from first principles.

Labels are 1 (positive) or 0 (negative). Return 0.0 when a metric would divide by 0.

Check your work:
    python -m pytest checks/test_week22.py
"""


def confusion(actual, predicted):
    """Return {"tp": ..., "fp": ..., "fn": ..., "tn": ...}."""
    raise NotImplementedError


def precision(counts):
    """Of everything predicted positive, what share was right? Takes confusion() output."""
    raise NotImplementedError


def recall(counts):
    """Of everything actually positive, what share was found?"""
    raise NotImplementedError


def specificity(counts):
    """Of everything actually negative, what share was correctly left alone?"""
    raise NotImplementedError


def f1(counts):
    """Return the harmonic mean of precision and recall: 2PR / (P + R)."""
    raise NotImplementedError


def roc_auc(actual, scores):
    """Return the chance that a random positive scores higher than a random negative.

    Compare every positive with every negative. A tie counts as half.
    """
    raise NotImplementedError
