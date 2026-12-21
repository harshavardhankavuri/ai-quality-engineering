"""Week 47 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week47.py
"""

import re


def fixed_chunks(text, size, overlap=0):
    """Split text into chunks of `size` characters, each repeating `overlap` characters.

    Stop when the end of the text is reached, so the last chunk is never just a
    repeat. Raise ValueError unless 0 <= overlap < size.
    fixed_chunks("abcdefghij", 4, 1) -> ["abcd", "defg", "ghij"]
    """
    raise NotImplementedError


def split_sentences(text):
    """Return the sentences in the text, without spaces around them."""
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n{2,}", text) if s.strip()]


def sentence_chunks(text, max_size):
    """Join whole sentences, with a space, into chunks of at most max_size characters.

    A single sentence longer than max_size becomes its own chunk. Never cut one.
    """
    raise NotImplementedError


def count_cut_sentences(text, chunks):
    """Return how many sentences of the text do not appear whole in any chunk."""
    raise NotImplementedError
