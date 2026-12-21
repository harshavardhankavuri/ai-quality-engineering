import itertools

import pytest

from week68_observability.exercises import cost_by, find_orphans, span_tree
from week68_observability.telemetry import Tracer, dashboard, find_alerts


def span(span_id, parent, name="s", start=0, end=10, trace="t"):
    return {"trace_id": trace, "span_id": span_id, "parent_id": parent, "name": name, "start_ms": start, "end_ms": end}


def test_span_tree():
    spans = [span(3, 1, "generation", 120, 900), span(1, None, "request", 0, 950), span(4, 3, "model", 130, 890),
             span(2, 1, "retrieval", 0, 120)]
    assert span_tree(spans) == ["request 950 ms", "  retrieval 120 ms", "  generation 780 ms", "    model 760 ms"]


def test_find_orphans():
    assert find_orphans([span(1, None), span(2, 1), span(3, 9), span(4, 1, trace="other")]) == [3, 4]


def test_cost_by():
    calls = [{"model": "a", "input_tokens": 1000, "output_tokens": 500, "team": "x"},
             {"model": "b", "input_tokens": 1000, "output_tokens": 0, "team": "x"},
             {"model": "a", "input_tokens": 1000, "output_tokens": 0, "team": "y"}]
    prices = {"a": (1, 4), "b": (10, 10)}
    assert cost_by(calls, "team", prices) == {"x": 0.013, "y": 0.001}
    with pytest.raises(KeyError):
        cost_by([{**calls[0], "model": "new"}], "team", prices)


@pytest.fixture
def tracer():
    ticks = itertools.count(0, 10)
    return Tracer("t1", clock=lambda: next(ticks))


def test_nested_spans(tracer):
    with tracer.span("request"):
        with tracer.span("retrieval", chunks=3):
            pass
        with tracer.span("generation", model="m1") as current:
            current["attributes"]["output_tokens"] = 7
    with tracer.span("other"):
        pass
    assert [(s["span_id"], s["parent_id"], s["name"]) for s in tracer.spans] == [
        (1, None, "request"), (2, 1, "retrieval"), (3, 1, "generation"), (4, None, "other")]
    assert (tracer.spans[0]["start_ms"], tracer.spans[0]["end_ms"]) == (0, 50)
    assert tracer.spans[2]["attributes"] == {"model": "m1", "output_tokens": 7}
    assert {s["trace_id"] for s in tracer.spans} == {"t1"}


def test_errors_end_the_span(tracer):
    with pytest.raises(TimeoutError):
        with tracer.span("request"):
            with tracer.span("generation"):
                raise TimeoutError("secret text")
    assert [s["error"] for s in tracer.spans] == ["TimeoutError", "TimeoutError"]
    assert all(s["end_ms"] is not None for s in tracer.spans) and "secret text" not in str(tracer.spans)
    with tracer.span("next"):
        pass
    assert tracer.spans[-1]["parent_id"] is None


def test_sensitive_attributes_are_dropped(tracer):
    with tracer.span("generation", prompt="my diagnosis is...", model="m1") as current:
        current["attributes"]["answer"] = "private"
    assert tracer.spans[0]["attributes"] == {"model": "m1"}


def trace(latency, error=None, **attributes):
    root = {**span(1, None, end=latency), "attributes": {}, "error": None}
    return [root, {**span(2, 1, end=5), "attributes": attributes, "error": error}]


def test_dashboard():
    traces = [trace(n, input_tokens=10, output_tokens=5, cost=0.5) for n in range(1, 20)] + [trace(999, "TimeoutError")]
    metrics = dashboard(traces)
    assert metrics == {"requests": 20, "error_rate": 0.05, "p95_latency_ms": 19, "total_tokens": 285,
                       "cost_per_request": pytest.approx(0.475)}
    assert dashboard([])["p95_latency_ms"] is None and dashboard([])["requests"] == 0


def test_find_alerts():
    metrics = {"error_rate": 0.05, "p95_latency_ms": None, "cost_per_request": 2}
    assert find_alerts(metrics, {"error_rate": 0.05, "p95_latency_ms": 1, "cost_per_request": 1}) == ["cost_per_request"]
    with pytest.raises(KeyError):
        find_alerts(metrics, {"eror_rate": 0.1})
