"""Week 45 exercises: the smallest RAG pipeline that works.

Check your work:
    python -m pytest checks/test_week45.py
"""

import re

COMMON_WORDS = {"a", "an", "the", "is", "are", "do", "does", "how", "long", "what", "can", "i",
                "my", "to", "of", "in", "on", "for"}


def keywords(text):
    """Return the set of lower-case words, without COMMON_WORDS."""
    return set(re.findall(r"\w+", text.lower())) - COMMON_WORDS


def retrieve(question, documents, top_k=2):
    """Return up to top_k (source, text) pairs, best first.

    documents maps a source name to its text. Score each by the number of shared
    keywords(). Leave out documents that share none. Break ties by source name.
    """
    raise NotImplementedError


def build_prompt(question, evidence):
    """Return a prompt with the question and each piece of evidence as "[source] text"."""
    raise NotImplementedError


def answer(question, documents, generate):
    """Return {"answer": ..., "sources": [...]}.

    generate is a function that takes a prompt and returns text. With no evidence,
    do not call it: return "I don't know." with no sources.
    """
    raise NotImplementedError
