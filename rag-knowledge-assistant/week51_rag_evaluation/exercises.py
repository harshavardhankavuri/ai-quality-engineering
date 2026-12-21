"""Week 51 exercises: RAG metrics from labels.

Ragas asks a model for these labels. Here they are given, so you can see the arithmetic.

Check your work:
    python -m pytest checks/test_week51.py
"""


def context_precision(relevant_flags):
    """Return how well relevant chunks are ranked, from 0.0 to 1.0.

    relevant_flags has True or False for each retrieved chunk, in rank order. For each
    relevant chunk, take the precision of the list up to its position. Return the average
    of those, or 0.0 with no relevant chunks.
    context_precision([True, False, True]) -> (1/1 + 2/3) / 2
    """
    raise NotImplementedError


def context_recall(reference_claims):
    """Return the share of reference claims that the retrieved context supports.

    reference_claims maps each claim in the reference answer to True or False.
    Return 0.0 for an empty dictionary.
    """
    raise NotImplementedError


def faithfulness(answer_claims):
    """Return the share of the answer's claims that the context supports.

    Return None if the answer makes no claims, such as an abstention.
    """
    raise NotImplementedError
