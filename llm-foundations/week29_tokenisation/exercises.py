"""Week 29 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week29.py
"""


def most_common_pair(tokens):
    """Return the most frequent neighbouring pair as a tuple, or None if there is none.

    If tied, return the pair that appears first.
    most_common_pair(["a", "b", "a", "b"]) -> ("a", "b")
    """
    raise NotImplementedError


def merge_pair(tokens, pair):
    """Return a new list where each occurrence of the pair is joined into one token.

    Work from left to right. merge_pair(["a", "a", "a"], ("a", "a")) -> ["aa", "a"]
    """
    raise NotImplementedError


def fit_to_budget(chunks, count_tokens, budget):
    """Return the chunks, in order from the first, that fit in the token budget.

    Stop at the first chunk that does not fit. count_tokens is a function that
    takes text and returns a number.
    """
    raise NotImplementedError
