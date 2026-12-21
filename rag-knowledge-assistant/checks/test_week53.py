import pytest

from week53_rag_release.exercises import corpus_version, needs_evaluation, slowest_stage
from week53_rag_release.release_check import check_release, failed_stage, find_regressions, measure


def test_corpus_version():
    base = {"a": "one", "b": "two"}
    assert corpus_version(base) == corpus_version({"b": "two", "a": "one"}) and len(corpus_version(base)) == 12
    variants = [{"a": "one"}, {"a": "one", "b": "two!"}, {"a": "one", "c": "two"}, {"a": "oneb", "b": "two"},
                {"ab": "one", "b": "two"}, {"a": "two", "b": "one"}, base]
    assert len({corpus_version(v) for v in variants}) == len(variants)


def test_needs_evaluation():
    assert needs_evaluation({"corpus": "a", "prompt": 1, "old": 1}, {"corpus": "b", "prompt": 1, "new": None}) == [
        "corpus", "new", "old"]
    assert needs_evaluation({"a": 1}, {"a": 1}) == []


def test_slowest_stage():
    assert slowest_stage([{"retrieval": 100, "generation": 300}, {"retrieval": 100, "generation": 500}]) == (
        "generation", 0.8)


def result(name, retrieved=True, answered=True, latency=100):
    return {"id": name, "retrieved_ok": retrieved, "answer_ok": answered, "latency_ms": latency}


def run(*results, **versions):
    return {"versions": versions, "results": list(results)}


@pytest.mark.parametrize("retrieved, answered, expected", [
    (True, True, None), (True, False, "generation"), (False, False, "retrieval"), (False, True, "retrieval")])
def test_failed_stage(retrieved, answered, expected):
    assert failed_stage(result("a", retrieved, answered)) == expected


def test_find_regressions():
    before = run(result("a"), result("b"), result("c", answered=False), result("d"), result("e"))
    after = run(result("a"), result("b", retrieved=False), result("c", answered=False), result("e", answered=False),
                result("new", answered=False))
    assert find_regressions(before, after) == [("b", "retrieval"), ("d", "missing"), ("e", "generation")]


def test_measure():
    facts = measure(run(*[result(str(n), answered=n > 4, latency=n) for n in range(1, 21)]))
    assert facts == {"retrieval": 1.0, "answer": 0.8, "p95_latency_ms": 19}


def test_healthy_release():
    outcome = check_release(run(result("a"), corpus="v1", prompt=1), run(result("a"), corpus="v2", prompt=1))
    assert outcome == {"release": True, "reasons": [], "changed": ["corpus"], "regressions": []}


@pytest.mark.parametrize("results, word", [
    ([result("x", answered=False)], "answer"), ([result("x", retrieved=False)], "retrieval"),
    ([result("x", latency=3001)], "p95_latency_ms"), ([], ""),
])
def test_blocked_release(results, word):
    outcome = check_release(run(), run(*results))
    assert outcome["release"] is False
    assert any(word in reason for reason in outcome["reasons"])


def test_one_regression_blocks_a_good_average():
    before = run(*[result(str(n)) for n in range(50)])
    after = run(*[result(str(n), answered=n != 7) for n in range(50)])
    outcome = check_release(before, after)
    assert outcome["release"] is False and len(outcome["reasons"]) == 1
    assert "7" in outcome["reasons"][0] and "generation" in outcome["reasons"][0]
