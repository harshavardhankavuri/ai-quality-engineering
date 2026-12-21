"""Week 26 assignment: a TF-IDF ticket classifier.

Run it from the ml-quality-harness folder:
    python week26_nlp_foundations/text_classifier.py

Check your work:
    python -m pytest checks/test_week26.py
"""

import json
from pathlib import Path


TICKETS = Path(__file__).parent / "data" / "tickets.json"


def load_tickets(path=TICKETS):
    """Return (texts, labels)."""
    tickets = json.loads(path.read_text(encoding="utf-8"))
    return [t["text"] for t in tickets], [t["label"] for t in tickets]


def train(texts, labels):
    """Return a fitted pipeline: TF-IDF followed by logistic regression."""
    raise NotImplementedError


def has_known_words(model, text):
    """Return True if the text has at least one word that the model saw in training.

    Hint: the first pipeline step is model[0]. Its transform() result has .nnz,
    the number of non-zero values.
    """
    raise NotImplementedError


def classify(model, text, min_confidence=0.4):
    """Return {"label", "confidence"} for one ticket.

    The label is "unknown" when the text has no known words (confidence 0.0) or
    when the highest probability is below min_confidence. Text that is not a
    string raises TypeError.
    """
    raise NotImplementedError


def main():
    model = train(*load_tickets())
    for text in ("I cannot log in", "cannot lgoin to my acount", "", "Bonjour", "refund and crash"):
        print(repr(text), classify(model, text))


if __name__ == "__main__":
    main()
