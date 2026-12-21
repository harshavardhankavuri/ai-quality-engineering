"""Week 23 exercises: regression metrics from first principles.

A residual is actual minus predicted.

Check your work:
    python -m pytest checks/test_week23.py
"""


def mae(actual, predicted):
    """Return the mean absolute error."""
    raise NotImplementedError


def rmse(actual, predicted):
    """Return the square root of the mean squared error."""
    raise NotImplementedError


def r_squared(actual, predicted):
    """Return 1 - (squared error of the model / squared error of predicting the mean)."""
    raise NotImplementedError


def describe_bias(actual, predicted, tolerance=0.5):
    """Return "too low", "too high" or "balanced" for the predictions overall.

    Use the mean residual. Within the tolerance, in either direction, is balanced.
    """
    raise NotImplementedError
