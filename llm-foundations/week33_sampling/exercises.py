"""Week 33 exercises: how the next token is chosen.

probabilities is a dictionary such as {"yes": 0.7, "no": 0.3}.

Check your work:
    python -m pytest checks/test_week33.py
"""


def apply_temperature(scores, temperature):
    """Turn {token: score} into {token: probability}.

    Divide each score by the temperature, then apply softmax. A temperature of 0
    gives the top token probability 1.0 (the first in sorted order if tied) and
    the others 0.0. A negative temperature raises ValueError.
    """
    raise NotImplementedError


def top_p_filter(probabilities, top_p):
    """Keep the most likely tokens until their total reaches top_p, then rescale.

    The token that reaches or passes top_p is kept. The result adds up to 1.
    """
    raise NotImplementedError


def apply_stop(text, stop_sequences):
    """Cut the text just before the earliest stop sequence. Return it whole if none appear."""
    raise NotImplementedError
