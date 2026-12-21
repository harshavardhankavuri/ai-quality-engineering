import json
from pathlib import Path

import pytest

from checks.documents import find_gaps

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def report():
    return json.loads((ROOT / "capstone" / "performance.json").read_text(encoding="utf-8"))


def test_runbook_is_complete():
    assert find_gaps(ROOT / "week75_capstone_performance" / "runbook.md") == []


def test_workload_is_reproducible(report):
    assert report["environment"].strip() and report["command"].strip() and report["limitations"].strip()
    assert isinstance(report["mocked"], list)


def test_baseline_and_load(report):
    runs = {run["name"]: run for run in report["runs"]}
    assert {"baseline", "load"} <= set(runs)
    assert runs["load"]["users"] > runs["baseline"]["users"]
    for run in runs.values():
        assert run["requests"] > 0 and run["duration_s"] > 0 and run["p95_ms"] > 0, run["name"]
        assert 0 <= run["error_rate"] <= 1 and run["slowest_trace_id"], run["name"]


def test_results_are_within_the_limits(report):
    for run in report["runs"]:
        for name, limit in report["limits"].items():
            assert run[name] <= limit, f"{run['name']}: {name} is above its limit"
