"""Week 66 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week66.py
"""

import math


def percentile(values, percent):
    """Return the nearest-rank percentile: sort, then take item ceil(percent / 100 * n),
    counting from 1. Raise ValueError for an empty list."""
    raise NotImplementedError


def users_needed(requests_per_second, seconds_per_request, think_time=0):
    """Return how many simulated users create this load, rounded up.

    Little's law: users = request rate * (response time + think time).
    """
    raise NotImplementedError


def queue_length(arrivals_per_second, capacity_per_second, seconds):
    """Return how many requests wait after `seconds` of steady load, starting from an
    empty queue. Return 0 if the service can keep up."""
    raise NotImplementedError
