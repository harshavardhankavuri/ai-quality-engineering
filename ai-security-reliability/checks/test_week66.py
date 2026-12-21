from pathlib import Path

import pytest

from week66_load_testing.exercises import percentile, queue_length, users_needed
from week66_load_testing.load_report import compare_with_baseline, drop_warm_up, stage_breakdown, summarise

SCRIPT = Path(__file__).resolve().parent.parent / "week66_load_testing" / "load_test.js"


@pytest.mark.parametrize("percent, expected", [(50, 50), (95, 95), (99, 99), (100, 100), (0, 1)])
def test_percentile(percent, expected):
    assert percentile(list(range(100, 0, -1)), percent) == expected


def test_percentile_of_nothing():
    with pytest.raises(ValueError):
        percentile([], 50)


@pytest.mark.parametrize("rate, response, think, expected", [(10, 0.5, 0, 5), (10, 0.5, 1, 15), (3, 0.5, 0, 2)])
def test_users_needed(rate, response, think, expected):
    assert users_needed(rate, response, think) == expected


def test_queue_length():
    assert queue_length(10, 8, 60) == 120 and queue_length(5, 8, 60) == 0


def sample(latency, ok=True, at=0, **stages):
    return {"at": at, "latency_ms": latency, "ok": ok, "stages": stages}


def test_summarise_ignores_fast_errors():
    samples = [sample(100), sample(200), sample(300), sample(1, ok=False)]
    assert summarise(samples, 2) == {
        "requests": 4, "throughput": 1.5, "error_rate": 0.25, "p50": 200, "p95": 300, "p99": 300}


def test_summarise_total_failure():
    summary = summarise([sample(1, ok=False)], 1)
    assert (summary["error_rate"], summary["throughput"], summary["p95"]) == (1, 0, None)
    with pytest.raises(ValueError):
        summarise([], 1)


def test_stage_breakdown():
    samples = [sample(1, retrieval=10, generation=n) for n in range(1, 21)] + [sample(1, False, retrieval=999)]
    assert stage_breakdown(samples) == {"retrieval": 10, "generation": 19}


def test_drop_warm_up():
    assert [s["at"] for s in drop_warm_up([sample(1, at=0), sample(1, at=5), sample(1, at=9)], 5)] == [5, 9]


BASE = {"requests": 9, "throughput": 10, "error_rate": 0.0, "p50": 100, "p95": 200, "p99": 400}


@pytest.mark.parametrize("changes, expected", [
    ({}, []), ({"p95": 219, "p50": 50}, []), ({"p95": 221}, ["p95"]), ({"throughput": 8.9}, ["throughput"]),
    ({"error_rate": 0.02, "p99": None}, ["error_rate", "p99"]), ({"throughput": 50}, []),
])
def test_compare_with_baseline(changes, expected):
    assert compare_with_baseline(BASE, {**BASE, **changes}) == expected


def test_k6_script_has_thresholds_and_scenarios():
    code = "\n".join(line for line in SCRIPT.read_text(encoding="utf-8").splitlines()
                     if not line.strip().startswith("//"))
    for expected in ("thresholds", "http_req_failed", "http_req_duration", "p(95)", "scenarios"):
        assert expected in code
