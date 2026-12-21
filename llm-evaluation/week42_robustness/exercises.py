"""Week 42 exercises: make variants of a prompt.

Check your work:
    python -m pytest checks/test_week42.py
"""


def add_typo(text, seed):
    """Swap two neighbouring letters inside one word, chosen using the seed.

    Choose among neighbours that are both letters and are different. The same text
    and seed always give the same result. If there is nothing to swap, return the
    text unchanged.
    """
    raise NotImplementedError


def format_variants(text):
    """Return {"upper", "lower", "spaces", "no_punctuation"} versions of the text.

    spaces: every space becomes three spaces. no_punctuation: keep only letters,
    digits and spaces.
    """
    raise NotImplementedError


def pass_rate_range(pass_rates):
    """Return (lowest, highest, difference), rounded to 2 decimal places."""
    raise NotImplementedError
