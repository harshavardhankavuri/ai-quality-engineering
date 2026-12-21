"""Week 49 exercises: retrieval metrics and rank fusion.

ranked is a list of sources, best first. relevant is a collection of sources.

Check your work:
    python -m pytest checks/test_week49.py
"""


def recall_at_k(ranked, relevant, k):
    """Return the share of the relevant sources that are in the first k results."""
    raise NotImplementedError


def precision_at_k(ranked, relevant, k):
    """Return the share of the first k results that are relevant.

    Divide by the number of results returned, if fewer than k. Return 0.0 for none.
    """
    raise NotImplementedError


def reciprocal_rank(ranked, relevant):
    """Return 1 / the position (from 1) of the first relevant result, or 0.0 if none."""
    raise NotImplementedError


def fuse_rankings(rankings, k=60):
    """Combine several ranked lists into one, best first, with reciprocal rank fusion.

    Each list gives a source 1 / (k + position), counting from 1. Add the scores up.
    Break ties by name.
    """
    raise NotImplementedError
