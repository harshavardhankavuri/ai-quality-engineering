"""Week 49 assignment: filtered retrieval and its evaluation.

Each chunk is {"id", "source", "text", "metadata"}. score(query, text) is any function
that returns a number, where higher means more similar.

Check your work:
    python -m pytest checks/test_week49.py
"""

try:
    from week49_retrieval.exercises import recall_at_k, reciprocal_rank
except ModuleNotFoundError:  # when this file is run directly
    from exercises import recall_at_k, reciprocal_rank


def matches(metadata, filters):
    """Return True if the metadata has every filter value.

    A filter value that is a list means "any of these". A key missing from the
    metadata never matches, so a chunk without an audience label stays hidden.
    """
    raise NotImplementedError


def retrieve(query, chunks, score, top_k=3, threshold=0.0, filters=None):
    """Return up to top_k chunks, best first, each as a copy with a "score".

    Apply the filters BEFORE ranking. Leave out scores below the threshold. Break
    ties by chunk ID. A top_k below 1 raises ValueError.
    """
    raise NotImplementedError


def unique_sources(results):
    """Return the source names in rank order, without repeats."""
    raise NotImplementedError


def evaluate(queries, search, k):
    """Evaluate search(query), which returns ranked results.

    Return {"recall", "mrr", "correct_empty", "misses"}:
    recall and mrr (mean reciprocal rank): averages over queries with relevant sources,
      using unique_sources() and the first k of them
    correct_empty: the share of queries without relevant sources that returned nothing
    misses: the answerable queries whose recall is 0
    Use None for an average with no queries.
    """
    raise NotImplementedError
