import json
from collections import Counter
from pathlib import Path

import pytest

from week49_retrieval.exercises import fuse_rankings, precision_at_k, recall_at_k, reciprocal_rank
from week49_retrieval.retriever import evaluate, matches, retrieve, unique_sources

QUERIES = Path(__file__).resolve().parent.parent / "week49_retrieval" / "data" / "queries.json"


def test_metrics():
    ranked = ["x", "a", "b", "y"]
    assert [recall_at_k(ranked, {"a", "b"}, k) for k in (1, 2, 3)] == [0, 0.5, 1]
    assert [precision_at_k(ranked, {"a", "b"}, k) for k in (1, 2, 4)] == [0, 0.5, 0.5]
    assert precision_at_k([], {"a"}, 3) == 0.0 and precision_at_k(["a"], {"a"}, 5) == 1.0
    assert reciprocal_rank(ranked, {"a", "b"}) == 0.5 and reciprocal_rank(ranked, {"z"}) == 0.0


def test_fuse_rankings():
    assert fuse_rankings([["a", "b", "c"], ["b", "d"]])[0] == "b"
    assert fuse_rankings([["a"], ["b"]]) == ["a", "b"]


@pytest.mark.parametrize("filters, expected", [
    ({}, True), ({"audience": "staff"}, True), ({"audience": ["public", "staff"]}, True),
    ({"audience": "public"}, False), ({"audience": "staff", "year": 2025}, False), ({"team": "x"}, False),
])
def test_matches(filters, expected):
    assert matches({"audience": "staff", "year": 2026}, filters) is expected


def chunk(name, text, audience="public"):
    return {"id": name, "source": name.split("#")[0], "text": text, "metadata": {"audience": audience}}


def overlap(query, text):
    return len(set(query.lower().split()) & set(text.lower().split()))


CHUNKS = [chunk("b#0", "refund time"), chunk("a#0", "refund rules"), chunk("s#0", "staff refund time now", "staff"),
          chunk("c#0", "delivery")]


def test_retrieve_ranks_and_limits():
    results = retrieve("refund time", CHUNKS, overlap, top_k=3, threshold=1)
    assert [(r["id"], r["score"]) for r in results] == [("b#0", 2), ("s#0", 2), ("a#0", 1)]
    assert "score" not in CHUNKS[0]
    assert len(retrieve("refund time", CHUNKS, overlap, top_k=1)) == 1
    with pytest.raises(ValueError):
        retrieve("refund", CHUNKS, overlap, top_k=0)


def test_filter_runs_before_ranking():
    results = retrieve("staff refund time now", CHUNKS, overlap, top_k=1, filters={"audience": "public"})
    assert [r["id"] for r in results] == ["b#0"]


def test_filtered_content_is_never_scored():
    seen = []

    def spy(query, text):
        seen.append(text)
        return 1

    retrieve("q", CHUNKS, spy, filters={"audience": "public"})
    assert not any("staff" in text for text in seen)


def test_unique_sources():
    assert unique_sources([{"source": "b"}, {"source": "a"}, {"source": "b"}]) == ["b", "a"]


def test_evaluate():
    answers = {"q1": ["x", "a", "a"], "q2": ["x"], "q3": [], "q4": ["a"]}
    queries = [{"query": "q1", "relevant": ["a"]}, {"query": "q2", "relevant": ["b"]},
               {"query": "q3", "relevant": []}, {"query": "q4", "relevant": []}]
    result = evaluate(queries, lambda q: [{"source": s} for s in answers[q]], k=2)
    assert result == {"recall": 0.5, "mrr": 0.25, "correct_empty": 0.5, "misses": ["q2"]}
    assert evaluate([], lambda q: [], k=2)["recall"] is None


def test_your_query_set():
    queries = json.loads(QUERIES.read_text(encoding="utf-8"))
    kinds = Counter(query["kind"] for query in queries)
    assert len(queries) >= 12
    assert all(kinds[kind] >= 2 for kind in ("direct", "paraphrased", "ambiguous", "unanswerable"))
    assert all(bool(q["relevant"]) == (q["kind"] != "unanswerable") for q in queries)
