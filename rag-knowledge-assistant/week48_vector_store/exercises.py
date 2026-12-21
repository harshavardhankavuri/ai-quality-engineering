"""Week 48 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week48.py
"""


def normalise(vector):
    """Return the vector scaled to length 1. A vector of zeros raises ValueError."""
    raise NotImplementedError


def nearest(query, vectors, top_k):
    """Return up to top_k (ID, similarity) pairs, best first. Break ties by ID.

    vectors maps an ID to a vector. Use cosine similarity.
    """
    raise NotImplementedError


def plan_update(stored, current):
    """Compare two {chunk ID: content hash} dictionaries.

    Return {"add": [...], "update": [...], "delete": [...]}, each sorted.
    """
    raise NotImplementedError
