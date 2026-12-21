import json
from pathlib import Path

import pytest

from week44_quality_gate.exercises import percentile, weighted_score, wilson_interval
from week44_quality_gate.quality_gate import decide, main, measure, render

SAMPLE = Path(__file__).resolve().parent.parent / "week44_quality_gate" / "data" / "results.json"
LIMITS = {"min_cases": 2, "pass_rate": 0.5, "format_rate": 0.5, "p95_latency_ms": 100, "total_cost": 1.0}


def result(name="A", severity="minor", passed=True, graded_by="deterministic", **changes):
    return {"id": name, "severity": severity, "passed": passed, "graded_by": graded_by,
            "valid_format": True, "latency_ms": 100, "cost": 0.5, **changes}


def test_weighted_score():
    assert weighted_score([("critical", False), ("minor", True), ("major", True)]) == pytest.approx(4 / 14)
    assert weighted_score([]) == 0.0


@pytest.mark.parametrize("percent, expected", [(50, 20), (75, 30), (95, 40), (100, 40), (0, 10)])
def test_percentile(percent, expected):
    assert percentile([40, 10, 30, 20], percent) == expected


def test_wilson_interval():
    assert wilson_interval(90, 100) == pytest.approx((0.8256, 0.9448), abs=1e-3)
    low, high = wilson_interval(10, 10)
    assert low < 0.75 and high == pytest.approx(1.0)


def test_measure():
    facts = measure([result("A"), result("B", "critical", False, "judge", valid_format=False, latency_ms=900),
                     result("C", "major", False, "human"), result("D", graded_by="judge")])
    assert (facts["cases"], facts["pass_rate"], facts["format_rate"]) == (4, 0.5, 0.75)
    assert (facts["p95_latency_ms"], facts["total_cost"]) == (900, 2.0)
    assert facts["critical_failures"] == ["B"]
    assert facts["by_grader"] == {"deterministic": {"cases": 1, "passed": 1},
                                  "judge": {"cases": 2, "passed": 1}, "human": {"cases": 1, "passed": 0}}


def test_values_at_the_limit_are_accepted():
    assert decide(measure([result("A"), result("B", passed=False)]), LIMITS) == []


def test_one_critical_failure_blocks_a_high_score():
    results = [result(str(n), cost=0) for n in range(99)] + [result("BAD", "critical", False, cost=0)]
    reasons = decide(measure(results), LIMITS)
    assert len(reasons) == 1 and "BAD" in reasons[0]


@pytest.mark.parametrize("results, word", [
    ([result()], "1"),
    ([result(passed=False), result(passed=False), result()], "pass_rate"),
    ([result(valid_format=False), result(valid_format=False), result(cost=0)], "format_rate"),
    ([result(latency_ms=101), result()], "p95_latency_ms"),
    ([result(cost=0.6), result()], "total_cost"),
])
def test_each_limit_blocks(results, word):
    reasons = decide(measure(results), LIMITS)
    assert any(word in reason for reason in reasons)


def test_render_separates_evidence():
    facts = measure([result("A"), result("B", graded_by="judge")])
    text = render(facts, [])
    assert "RELEASE" in text
    assert text.index("Measured") < text.index("Judge estimates") < text.index("Human-reviewed")
    assert "BLOCK" in render(facts, ["reason one"]) and "reason one" in render(facts, ["reason one"])


def test_main_blocks_the_sample(capsys):
    assert main([str(SAMPLE)]) == 1
    assert "POL-002" in capsys.readouterr().out


def test_main_releases_a_clean_run(tmp_path):
    rows = json.loads(SAMPLE.read_text(encoding="utf-8"))
    path = tmp_path / "clean.json"
    path.write_text(json.dumps([{**row, "passed": True} for row in rows]), encoding="utf-8")
    assert main([str(path)]) == 0


@pytest.mark.parametrize("content", [None, "[{", "[]"])
def test_main_never_releases_without_evidence(content, tmp_path, capsys):
    path = tmp_path / "bad.json"
    if content is not None:
        path.write_text(content, encoding="utf-8")
    assert main([str(path)]) == 1
    assert capsys.readouterr().err.strip()
