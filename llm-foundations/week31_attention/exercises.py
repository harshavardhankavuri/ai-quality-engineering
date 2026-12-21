"""Week 31 exercises: attention with small numbers, in plain Python.

Check your work:
    python -m pytest checks/test_week31.py
"""


def softmax(scores):
    """Turn scores into weights that add up to 1.

    Each weight is e^score divided by the sum of every e^score. Subtract the
    highest score from each first, so that large scores do not overflow.
    """
    raise NotImplementedError


def attention_weights(query, keys):
    """Return one weight per key.

    Score each key as dot(query, key) / sqrt(length of the query), then softmax.
    """
    raise NotImplementedError


def attend(query, keys, values):
    """Return the average of the values (vectors), weighted by attention_weights()."""
    raise NotImplementedError


def causal_mask(length):
    """Return rows of True and False: may position `row` look at position `column`?

    Each token may look at itself and earlier tokens, never later ones.
    causal_mask(2) -> [[True, False], [True, True]]
    """
    raise NotImplementedError
