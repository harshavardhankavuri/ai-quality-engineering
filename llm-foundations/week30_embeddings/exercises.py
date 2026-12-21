"""Week 30 exercises: vectors in plain Python.

Check your work:
    python -m pytest checks/test_week30.py
"""


def dot(a, b):
    """Return the sum of the products of matching values.

    Raise ValueError if the vectors have different lengths.
    """
    raise NotImplementedError


def cosine_similarity(a, b):
    """Return dot(a, b) divided by the product of both lengths.

    Return 0.0 if either vector is all zeros.
    """
    raise NotImplementedError


def rank(query, items):
    """Return the item names, most similar to the query first.

    items maps a name to a vector. Break ties by name.
    """
    raise NotImplementedError
