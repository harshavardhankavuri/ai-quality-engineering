"""Week 40 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week40.py
"""


def cohen_kappa(first, second):
    """Return agreement between two raters, corrected for chance.

    observed = share of matching labels
    expected = for each label, (its share in first) * (its share in second), added up
    kappa = (observed - expected) / (1 - expected)
    If expected is 1, return 1.0.
    """
    raise NotImplementedError


def pairwise_winner(judge, question, first, second):
    """Compare two answers in both orders, to cancel position bias.

    judge(question, answer_a, answer_b) returns "A" or "B". Call it with the
    answers in both orders. Return "first" or "second" if both calls prefer the
    same answer, otherwise "tie".
    """
    raise NotImplementedError


def position_bias(verdicts):
    """Return the share of "A" verdicts minus 0.5, for pairs shown in both orders.

    0 means no preference for a position. 0.5 means it always chooses the first.
    """
    raise NotImplementedError
