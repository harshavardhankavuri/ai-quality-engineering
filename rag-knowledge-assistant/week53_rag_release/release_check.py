"""Week 53 assignment: decide whether a RAG release may go ahead.

Each result is {"id", "retrieved_ok": bool, "answer_ok": bool, "latency_ms": number}.
A run is {"versions": {...}, "results": [...]}.

Check your work:
    python -m pytest checks/test_week53.py
"""

import math

LIMITS = {"retrieval": 0.9, "answer": 0.85, "p95_latency_ms": 3000}


def failed_stage(result):
    """Return None if the answer is fine, "retrieval" if the right source was not
    retrieved, otherwise "generation".

    A correct answer without the right source is also a "retrieval" failure: it was
    not based on evidence.
    """
    raise NotImplementedError


def find_regressions(previous, current):
    """Return a sorted list of (case ID, stage) that were fine before and are not now.

    A case that disappeared is a regression with the stage "missing". New cases are
    not regressions.
    """
    raise NotImplementedError


def measure(run):
    """Return {"retrieval", "answer", "p95_latency_ms"}.

    retrieval and answer are the shares with retrieved_ok and answer_ok. The latency
    is the nearest-rank 95th percentile: sort, then take item ceil(0.95 * n).
    """
    raise NotImplementedError


def check_release(previous, current, limits=LIMITS):
    """Return {"release": bool, "reasons": [...], "changed": [...], "regressions": [...]}.

    changed: sorted names in "versions" whose value differs from the previous run.
    regressions: the result of find_regressions().
    reasons, which block the release: no results; each measure beyond its limit (name
    it); and any regression (name the case and the stage).
    """
    raise NotImplementedError
