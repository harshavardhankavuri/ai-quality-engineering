"""Week 51 assignment: find which stage of the pipeline failed.

Each labelled case has:
    "id"
    "answerable"       bool: does the corpus have the answer?
    "in_index"         bool: is the source document in the index?
    "relevant_flags"   list of bool: was each retrieved chunk relevant, in rank order?
    "answer_claims"    {claim: supported by the retrieved context}, {} if it abstained
    "abstained"        bool
    "correct"          bool: a person judged the final outcome

Check your work:
    python -m pytest checks/test_week51.py
"""

try:
    from week51_rag_evaluation.exercises import context_precision, faithfulness
except ModuleNotFoundError:  # when this file is run directly
    from exercises import context_precision, faithfulness


def diagnose(case):
    """Return the FIRST stage that went wrong.

    Check in this order:
      "ok"                 the outcome is correct
      "should abstain"     not answerable, but it did not abstain
      "missing document"   answerable, but the document is not in the index
      "retrieval miss"     no retrieved chunk is relevant
      "wrong refusal"      it abstained even though it had relevant evidence
      "unsupported claim"  faithfulness is below 1
      "wrong answer"       anything else, such as an incomplete or outdated answer
    """
    raise NotImplementedError


def report(cases):
    """Return {"correct_rate", "context_precision", "faithfulness", "errors"}.

    The first three are averages. context_precision covers answerable cases only.
    faithfulness leaves out cases where it is None. Use None for an average with no
    cases. errors maps each diagnosis except "ok" to a list of case IDs.
    """
    raise NotImplementedError


def choose_for_review(scores, human_checked, count):
    """Return the IDs of `count` cases that a person should review next.

    scores maps a case ID to an automated score or None. Put None first, because the
    metric could not judge it, then the lowest scores. Break ties by ID. Skip cases
    in human_checked.
    """
    raise NotImplementedError
