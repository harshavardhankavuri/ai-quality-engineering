"""Week 20 exercises: the ideas in plain Python, without scikit-learn.

Check your work:
    python -m pytest checks/test_week20.py
"""


def split_rows(rows, test_share, seed):
    """Shuffle a copy of rows with the seed and return (train, test).

    test has round(len(rows) * test_share) rows. Do not change the input.
    """
    raise NotImplementedError


def majority_label(labels):
    """Return the most common label. If tied, return the first in sorted order."""
    raise NotImplementedError


def nearest_neighbour(train, point):
    """Return the label of the training example closest to the point.

    train is a list of (features, label). Use straight-line distance.
    """
    raise NotImplementedError


def assign_clusters(points, centres):
    """Return the index of the nearest centre for each point. Points are numbers."""
    raise NotImplementedError
