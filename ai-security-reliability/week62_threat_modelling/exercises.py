"""Week 62 exercises. Likelihood and impact are whole numbers from 1 to 5.

Check your work:
    python -m pytest checks/test_week62.py
"""


def risk_level(likelihood, impact):
    """Return "critical", "high", "medium" or "low".

    The score is likelihood * impact. critical: 20 or more. high: 12 or more, or an
    impact of 5 whatever the score. medium: 6 or more. low: anything else. A value
    outside 1 to 5 raises ValueError.
    """
    raise NotImplementedError


def rank_risks(risks):
    """Return the risks sorted by score, highest first.

    If tied, put the higher impact first, then sort by "id". Do not change the input.
    """
    raise NotImplementedError


def uncovered_components(components, risks):
    """Return the components, in order, for which the register has no risk."""
    raise NotImplementedError
