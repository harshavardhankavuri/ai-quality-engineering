import json

import pytest

from week35_structured_output.behaviour_analyser import (
    FakeProvider,
    analyse,
    compare_runs,
    summarise,
)
from week35_structured_output.exercises import check_tool_call, estimate_cost, extract_json

REPORT = {"title": "Login fails", "severity": "high", "steps": ["Log in"]}
TOOLS = {"search": {"query": str, "limit": int}}


@pytest.mark.parametrize("text", [
    '{"a": {"b": 1}}', 'Sure! {"a": {"b": 1}} Anything else?', '```json\n{"a": {"b": 1}}\n```',
    'Use {braces}: {"a": {"b": 1}}',
])
def test_extract_json(text):
    assert extract_json(text) == {"a": {"b": 1}}


@pytest.mark.parametrize("text", ["", "no json", '{"a": ', "[1, 2]"])
def test_extract_json_failure(text):
    with pytest.raises(ValueError):
        extract_json(text)


def test_estimate_cost():
    assert estimate_cost(2000, 500, 1.0, 4.0) == 0.004


@pytest.mark.parametrize("name, arguments, expected", [
    ("search", {"query": "a", "limit": 5}, []), ("delete", {}, ["delete"]),
    ("search", {"query": "a"}, ["limit"]), ("search", {"query": "a", "limit": "5"}, ["limit"]),
    ("search", {"query": "a", "limit": True}, ["limit"]),
    ("search", {"query": 1, "limit": 5, "all": 1}, ["all", "query"]),
])
def test_check_tool_call(name, arguments, expected):
    problems = check_tool_call({"name": name, "arguments": arguments}, TOOLS)
    assert len(problems) == len(expected)
    assert all(any(word in problem for problem in problems) for word in expected)


def test_analyse_success():
    times = iter([10.0, 10.25])
    record = analyse(FakeProvider([json.dumps(REPORT)]), "two words", 3, "c1", clock=lambda: next(times))
    assert record == {
        "case_id": "c1", "model": "fake-1", "prompt_version": 3, "latency_ms": 250.0,
        "input_tokens": 2, "output_tokens": len(json.dumps(REPORT).split()),
        "status": "ok", "data": REPORT, "error": None}


@pytest.mark.parametrize("output", [
    "Sorry", json.dumps({**REPORT, "severity": "urgent"}), json.dumps({**REPORT, "steps": []}),
    json.dumps({**REPORT, "title": "x" * 81}), json.dumps({**REPORT, "extra": 1}),
])
def test_analyse_invalid_output(output):
    record = analyse(FakeProvider([output]), "p", 1, "c1")
    assert record["status"] == "invalid_output" and record["data"] is None and record["error"]
    assert record["output_tokens"] > 0


def test_analyse_provider_error():
    record = analyse(FakeProvider([TimeoutError("too slow")]), "p", 1, "c1")
    assert record["status"] == "provider_error" and "TimeoutError" in record["error"]
    assert record["input_tokens"] == 0 and record["latency_ms"] >= 0


def test_summarise():
    provider = FakeProvider([json.dumps(REPORT), "bad", TimeoutError(), "bad"])
    records = [analyse(provider, "p", 1, str(n)) for n in range(4)]
    summary = summarise(records)
    assert (summary["calls"], summary["success_rate"]) == (4, 0.25)
    assert summary["errors"] == {"invalid_output": 2, "provider_error": 1}
    assert summary["total_tokens"] == sum(r["input_tokens"] + r["output_tokens"] for r in records)
    assert summarise([])["success_rate"] == 0.0


def test_compare_runs():
    def run(**cases):
        return [{"case_id": k, "status": "ok" if v else "invalid_output", "data": v} for k, v in cases.items()]

    assert compare_runs(run(a=None, b=1, c=1, d=1, e=1), run(a=1, b=None, c=2, d=1, f=1)) == {
        "fixed": ["a"], "broken": ["b"], "changed": ["c"]}
