"""Week 29 assignment: a small byte-pair tokeniser.

It starts from single characters and learns which neighbours to join. Real
tokenisers use the same idea with far more data.

Run it from the llm-foundations folder:
    python week29_tokenisation/tokeniser.py

Check your work:
    python -m pytest checks/test_week29.py
"""

try:
    from week29_tokenisation.exercises import merge_pair, most_common_pair
except ModuleNotFoundError:  # when this file is run directly
    from exercises import merge_pair, most_common_pair


def train(text, merges):
    """Return up to `merges` learned pairs, in order.

    Start with one token per character. Repeat: find the most common pair, record
    it and merge it. Stop early when no pair appears at least twice.
    """
    raise NotImplementedError


def tokenise(text, learned):
    """Split new text into tokens by applying the learned pairs in order."""
    raise NotImplementedError


def build_vocabulary(text, learned):
    """Return {token: ID}. IDs count from 0.

    First come the distinct characters of the training text, sorted, then each
    merged token in the order it was learned.
    """
    raise NotImplementedError


def encode(text, learned, vocabulary):
    """Return token IDs. Use -1 for any token that is not in the vocabulary."""
    raise NotImplementedError


def main():
    training = "the test failed. the test passed. the tester retested the test. " * 3
    learned = train(training, 20)
    for text in ("the test passed", "der Test ist bestanden", "12345"):
        tokens = tokenise(text, learned)
        print(len(text), "characters,", len(tokens), "tokens:", tokens)


if __name__ == "__main__":
    main()
