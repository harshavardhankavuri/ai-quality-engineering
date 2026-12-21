"""Week 47 assignment: chunk documents and compare strategies.

Run it from the rag-knowledge-assistant folder:
    python week47_chunking/chunking.py

Check your work:
    python -m pytest checks/test_week47.py
"""

import re
from pathlib import Path

try:
    from week47_chunking.exercises import count_cut_sentences, fixed_chunks, sentence_chunks
except ModuleNotFoundError:  # when this file is run directly
    from exercises import count_cut_sentences, fixed_chunks, sentence_chunks

CORPUS = Path(__file__).resolve().parent.parent / "corpus"


def chunk_document(source, text, split, metadata=None):
    """Split a document and return a list of chunk dictionaries.

    split is a function that takes text and returns a list of text. Each chunk has:
      "id": the source, "#" and the position from 0, such as "returns.md#0"
      "source", "position" and "text"
      "metadata": its own copy of the metadata, {} by default
    """
    raise NotImplementedError


def top_chunk(question, chunks):
    """Return the chunk that shares the most distinct words with the question.

    Ignore case and punctuation. If tied, return the first.
    """
    raise NotImplementedError


def evaluate(documents, split, questions):
    """Compare one strategy. documents maps a source to its text.

    questions is a list of (question, text that the top chunk must contain).
    Return {"chunks", "average_size", "cut_sentences", "hit_rate"}. average_size is in
    characters, to 1 decimal place. hit_rate runs from 0.0 to 1.0.
    """
    raise NotImplementedError


QUESTIONS = [
    ("Within how many days can customers return an item?", "30 days"),
    ("When are refunds paid?", "5 working days"),
    ("How much does express delivery cost?", "6 pounds"),
    ("When is phone support open?", "9 am to 5 pm"),
    # TODO: add more questions of your own.
]


def main():
    documents = {path.name: path.read_text(encoding="utf-8") for path in sorted(CORPUS.glob("*.md"))}
    strategies = {
        "fixed 100": lambda text: fixed_chunks(text, 100),
        "fixed 100, overlap 30": lambda text: fixed_chunks(text, 100, 30),
        "sentences 100": lambda text: sentence_chunks(text, 100),
        "sentences 250": lambda text: sentence_chunks(text, 250),
    }
    for name, split in strategies.items():
        print(name, evaluate(documents, split, QUESTIONS))


if __name__ == "__main__":
    main()
