"""Week 26 exercises: bag-of-words from first principles.

Check your work:
    python -m pytest checks/test_week26.py
"""


def tokenise(text):
    """Return the lower-case words in order. A word is letters, digits or apostrophes.

    tokenise("Can't log in!") -> ["can't", "log", "in"]
    """
    raise NotImplementedError


def build_vocabulary(texts):
    """Return every distinct word in the texts, sorted."""
    raise NotImplementedError


def bag_of_words(text, vocabulary):
    """Return the count of each vocabulary word in the text. Ignore unknown words."""
    raise NotImplementedError


def inverse_document_frequency(word, texts):
    """Return log(number of texts / number of texts containing the word).

    Return 0.0 if no text contains the word.
    """
    raise NotImplementedError
