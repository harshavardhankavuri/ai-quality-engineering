"""Week 30 assignment: compare sentences with embeddings.

Run it from the llm-foundations folder:
    python week30_embeddings/similarity.py

Check your work:
    python -m pytest checks/test_week30.py
"""

import re

try:
    from week30_embeddings.exercises import cosine_similarity
except ModuleNotFoundError:  # when this file is run directly
    from exercises import cosine_similarity

PAIRS = [
    ("related", "The login test failed", "Signing in did not work"),
    ("unrelated", "The login test failed", "Bananas are rich in potassium"),
    ("misleading", "The login test passed", "The login test failed"),
    ("misleading", "The refund limit is 50 pounds", "The refund limit is 500 pounds"),
]


def word_vector(text, vocabulary):
    """Return how often each vocabulary word appears. A simple offline embedding."""
    words = re.findall(r"\w+", text.lower())
    return [words.count(word) for word in vocabulary]


def compare(first, second, embed=None):
    """Return the cosine similarity of two texts.

    embed is a function that takes a list of texts and returns a list of vectors.
    Without one, use word_vector with a vocabulary built from both texts.
    """
    raise NotImplementedError


def misleading_pairs(pairs, threshold, embed=None):
    """Return (first, second, score) for "misleading" pairs at or above the threshold.

    These would be accepted as "the same" by a check that trusts similarity alone.
    """
    raise NotImplementedError


def main():
    for kind, first, second in PAIRS:
        print(f"{compare(first, second):.2f}  {kind:10}  {first!r} / {second!r}")
    print("Wrongly accepted at 0.7:", len(misleading_pairs(PAIRS, 0.7)))


if __name__ == "__main__":
    main()
