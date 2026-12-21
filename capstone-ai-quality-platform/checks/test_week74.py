import json
import re
from pathlib import Path

import pytest

from checks.documents import find_gaps

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def findings():
    items = json.loads((ROOT / "capstone" / "findings.json").read_text(encoding="utf-8"))
    assert items, "Testing that finds nothing usually was not deep enough. Record what you found."
    return items


def test_report_is_complete():
    assert find_gaps(ROOT / "week74_capstone_hardening" / "security_report.md") == []


def test_findings_are_valid(findings):
    assert len({f["id"] for f in findings}) == len(findings)
    assert len({f["area"] for f in findings}) >= 2, "Look at more than one area"
    for finding in findings:
        assert finding["severity"] in ("critical", "high", "medium", "low"), finding["id"]
        assert finding["disposition"] in ("fixed", "accepted", "open"), finding["id"]
        assert finding["title"].strip() and finding["reason"].strip(), finding["id"]


def test_critical_findings_are_fixed_and_tested(findings):
    tests = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "capstone" / "tests").rglob("test_*.py"))
    names = set(re.findall(r"def (test_\w+)", tests))
    for finding in findings:
        if finding["severity"] == "critical":
            assert finding["disposition"] == "fixed", finding["id"]
            assert finding["regression_test"] in names, f"{finding['id']} needs a regression test"


def test_high_findings_are_not_open(findings):
    assert [f["id"] for f in findings if f["severity"] == "high" and f["disposition"] == "open"] == []
