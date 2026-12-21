"""Week 21 exercises: fit on training data, then apply everywhere.

Check your work:
    python -m pytest checks/test_week21.py
"""


def fit_scaler(train_values):
    """Return (mean, population standard deviation) of the training values.

    If every value is the same, return 1.0 as the deviation to avoid dividing by 0.
    """
    raise NotImplementedError


def apply_scaler(values, scaler):
    """Return (value - mean) / deviation for each value, using a fitted scaler."""
    raise NotImplementedError


def fill_missing(train, test):
    """Replace None in both lists with the median of the TRAINING values.

    Return (train, test) as new lists.
    """
    raise NotImplementedError


def find_leaked_ids(train, test):
    """Return the sorted IDs that appear in both sets. Each row has an "id"."""
    raise NotImplementedError
