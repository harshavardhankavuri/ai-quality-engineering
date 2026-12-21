import json
from pathlib import Path

import pytest
import yaml

from capstone.evaluate import evaluate, gate, grade, main

WORKFLOW = Path(__file__).resolve().parent.parent / "week73_capstone_ci" / "ci.yml"


def case(name="A", severity="major", status="answered", facts=("5 days",)):
    return {"id": name, "severity": severity, "question": name, "user": "customer", "expected_status": status,
            "must_contain": list(facts)}


def response(answer="It takes 5 Days", status="answered", citations=({"id": "r#0", "text": "x"},)):
    return {"answer": answer, "status": status, "citations": list(citations), "trace_id": "t1",
            "versions": {"model": "m1"}}


def test_grade():
    assert grade(case(), response()) == []
    assert "9 pounds" in grade(case(facts=["5 days", "9 pounds"]), response())[0]
    assert len(grade(case(), response(citations=()))) == 1
    assert len(grade(case(), response("I don't know", "abstained", ()))) == 2


def test_evaluate():
    def ask(question, user):
        if question == "C":
            raise TimeoutError("secret detail")
        return response("wrong" if question == "B" else "5 days")

    report = evaluate(ask, [case("A"), case("B", "critical"), case("C"), case("D")])
    assert (report["total"], report["passed"], report["pass_rate"]) == (4, 2, 0.5)
    assert report["versions"] == {"model": "m1"}
    assert [(f["id"], f["severity"], f["trace_id"]) for f in report["failures"]] == [
        ("B", "critical", "t1"), ("C", "major", None)]
    assert report["failures"][1]["problems"] == ["TimeoutError"]


@pytest.mark.parametrize("severity, rate, word", [("critical", 0.99, "X1"), ("minor", 0.89, "0.9")])
def test_gate_blocks(severity, rate, word):
    report = {"total": 100, "pass_rate": rate, "failures": [{"id": "X1", "severity": severity}]}
    reasons = gate(report, minimum=0.9)
    assert len(reasons) == 1 and word in reasons[0]


def test_gate_passes_and_needs_cases():
    assert gate({"total": 10, "pass_rate": 0.9, "failures": [{"id": "X", "severity": "minor"}]}, 0.9) == []
    assert gate({"total": 0, "pass_rate": 0.0, "failures": []}) != []


@pytest.mark.parametrize("answer, code", [("5 days", 0), ("no idea", 1)])
def test_main(answer, code, tmp_path):
    dataset = tmp_path / "cases.jsonl"
    dataset.write_text(json.dumps(case(severity="critical")) + "\n", encoding="utf-8")
    argv = ["--dataset", str(dataset), "--output-dir", str(tmp_path / "out")]
    assert main(argv, ask=lambda question, user: response(answer)) == code
    report = json.loads((tmp_path / "out" / "report.json").read_text(encoding="utf-8"))
    assert bool(report["blocked_by"]) == bool(code)


@pytest.fixture
def workflow():
    config = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    assert config, "Write the workflow first"
    return config


def test_workflow_structure(workflow):
    triggers = workflow.get("on", workflow.get(True))
    assert {"pull_request", "workflow_dispatch"} <= set(triggers)
    assert workflow["permissions"] == {"contents": "read"}
    assert {"tests", "evaluation", "security", "live-evaluation"} <= set(workflow["jobs"])


def test_offline_report_is_always_kept(workflow):
    steps = workflow["jobs"]["evaluation"]["steps"]
    assert any("capstone.evaluate" in step.get("run", "") for step in steps)
    upload = next(step for step in steps if "upload-artifact" in step.get("uses", ""))
    assert "always()" in str(upload.get("if")) or "!cancelled()" in str(upload.get("if"))


def test_live_spending_is_controlled(workflow):
    live = workflow["jobs"]["live-evaluation"]
    assert "workflow_dispatch" in str(live["if"]) and live["needs"] and "timeout-minutes" in live
    others = {name: job for name, job in workflow["jobs"].items() if name != "live-evaluation"}
    assert "secrets." not in json.dumps(others) and "secrets." not in json.dumps(workflow.get("env", {}))
