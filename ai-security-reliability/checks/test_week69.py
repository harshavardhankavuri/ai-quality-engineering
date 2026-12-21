import copy

import pytest

from week69_release_readiness.exercises import choose_rollback, has_drifted, stale_evidence
from week69_release_readiness.release_gate import decide, render

VERSIONS = {"code": "1.4", "model": "m2", "prompt": 7, "corpus": "c9"}


def make_release():
    suite = {"passed": True, "versions": dict(VERSIONS), "report": "reports/x.html"}
    return {"versions": dict(VERSIONS), "evidence": {n: copy.deepcopy(suite) for n in
                                                     ("regression", "security", "performance")},
            "risks": [{"id": "R-01", "level": "critical", "status": "mitigated", "owner": "Asha"},
                      {"id": "R-02", "level": "high", "status": "accepted", "owner": "Ben"},
                      {"id": "R-03", "level": "low", "status": "open", "owner": ""}],
            "rollback": {"target": "1.3", "owner": "Asha", "tested": True}}


def test_stale_evidence():
    evidence = {"b": {"versions": {"code": 1}}, "a": {"versions": {"code": 1}}, "c": {"versions": {"code": 2}}}
    assert stale_evidence(evidence, {"code": 2}) == ["a", "b"]


def test_choose_rollback():
    history = [{"version": v, "healthy": h} for v, h in (("1", True), ("2", True), ("3", False), ("4", True))]
    assert choose_rollback(history) == "2"
    assert choose_rollback(history[:1]) is None and choose_rollback([]) is None


@pytest.mark.parametrize("passed, total, expected", [(85, 100, False), (84, 100, True), (95, 100, False), (0, 29, None)])
def test_has_drifted(passed, total, expected):
    assert has_drifted({"passed": 90, "total": 100}, {"passed": passed, "total": total}) is expected


def test_healthy_release():
    assert decide(make_release()) == {"decision": "go", "reasons": [], "warnings": ["R-02"]}


def edit(path, value):
    def change(release):
        target = release
        for key in path[:-1]:
            target = target[key]
        if value is None:
            del target[path[-1]]
        else:
            target[path[-1]] = value

    return change


@pytest.mark.parametrize("change, word", [
    (edit(["evidence", "security"], None), "security"),
    (edit(["evidence", "regression", "passed"], False), "regression"),
    (edit(["evidence", "performance", "versions", "prompt"], 6), "performance"),
    (edit(["evidence", "security", "report"], ""), "security"),
    (edit(["risks", 0, "status"], "accepted"), "R-01"),
    (edit(["risks", 0, "status"], "open"), "R-01"),
    (edit(["risks", 1, "status"], "open"), "R-02"),
    (edit(["risks", 1, "owner"], ""), "R-02"),
    (edit(["rollback", "tested"], False), "rollback"),
    (edit(["rollback", "owner"], ""), "owner"),
    (edit(["rollback", "target"], ""), "target"),
])
def test_each_gap_blocks(change, word):
    release = make_release()
    change(release)
    outcome = decide(release)
    assert outcome["decision"] == "no-go"
    assert len(outcome["reasons"]) == 1 and word in outcome["reasons"][0]


def test_missing_rollback_plan():
    release = make_release()
    del release["rollback"]
    assert decide(release)["decision"] == "no-go"


def test_every_reason_is_reported():
    release = make_release()
    release["evidence"] = {}
    release["risks"][0]["status"] = "open"
    assert len(decide(release)["reasons"]) == 4


def test_render():
    release = make_release()
    text = render(release, {"decision": "no-go", "reasons": ["security: no evidence"], "warnings": ["R-02"]})
    for expected in ("NO-GO", "m2", "c9", "1.4", "security: no evidence", "R-02"):
        assert expected in text
