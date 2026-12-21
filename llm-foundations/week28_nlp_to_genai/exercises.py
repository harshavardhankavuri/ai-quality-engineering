"""Week 28 exercises: a tiny language model that predicts the next word.

Check your work:
    python -m pytest checks/test_week28.py
"""


def count_next_words(text):
    """Return {word: {next word: count}} for the lower-case text, split on spaces.

    count_next_words("a b a b a c") -> {"a": {"b": 2, "c": 1}, "b": {"a": 2}}
    """
    raise NotImplementedError


def next_word_probabilities(model, word):
    """Return {next word: probability}. Return {} for a word the model has never seen."""
    raise NotImplementedError


def generate(model, start, max_words):
    """Return text that begins with start and has at most max_words words.

    Add the most likely next word each time, and the first in sorted order if
    tied. Stop early when no next word is known.
    """
    raise NotImplementedError
