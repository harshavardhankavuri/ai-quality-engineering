"""Week 19 exercises: a written rule compared with a learned rule.

A response is "slow" or "ok". Humans labelled some examples.

Check your work:
    python -m pytest checks/test_week19.py
"""


def rule_label(time_ms):
    """Return "slow" when time_ms is over 1000, otherwise "ok". This is a written rule."""
    raise NotImplementedError


def accuracy(predicted, actual):
    """Return the share of matching labels from 0.0 to 1.0.

    Raise ValueError if the lists are empty or have different lengths.
    """
    raise NotImplementedError


def learn_threshold(times, labels):
    """Learn the limit that best separates "slow" from "ok".

    Try each value in times as the limit, where a time above the limit is "slow".
    Return the limit with the highest accuracy, and the smallest one if tied.
    """
    raise NotImplementedError
