"""Week 44 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week44.py
"""

import math

WEIGHTS = {"critical": 10, "major": 3, "minor": 1}


def weighted_score(results):
    """Return the passed weight / total weight, from 0.0 to 1.0.

    results is a list of (severity, passed). Use WEIGHTS. With no results, return 0.0.
    """
    raise NotImplementedError


def percentile(values, percent):
    """Return the nearest-rank percentile: sort, then take item ceil(percent/100 * n).

    Items count from 1. percentile([10, 20, 30, 40], 50) -> 20
    """
    raise NotImplementedError


def wilson_interval(passed, total, z=1.96):
    """Return the (low, high) range for the true pass rate, at about 95% confidence.

    p = passed / total
    centre = (p + z*z / (2*total)) / (1 + z*z / total)
    margin = z * sqrt(p*(1-p)/total + z*z / (4*total*total)) / (1 + z*z / total)
    """
    raise NotImplementedError
