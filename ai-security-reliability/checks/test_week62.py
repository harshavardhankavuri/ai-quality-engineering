import json

import pytest

from week62_threat_modelling.exercises import rank_risks, risk_level, uncovered_components
from week62_threat_modelling.risk_register import REGISTER, check_register

VALID = {"id": "R-01", "component": "retrieval", "risk": "Leak", "likelihood": 3, "impact": 5,
         "treatment": "mitigate", "mitigation": "Filter", "owner": "Team", "evidence": "test_leak"}


@pytest.mark.parametrize("likelihood, impact, expected", [
    (5, 4, "critical"), (4, 5, "critical"), (3, 4, "high"), (1, 5, "high"), (2, 3, "medium"), (5, 1, "low")])
def test_risk_level(likelihood, impact, expected):
    assert risk_level(likelihood, impact) == expected


@pytest.mark.parametrize("likelihood, impact", [(0, 3), (3, 6)])
def test_risk_level_rejects(likelihood, impact):
    with pytest.raises(ValueError):
        risk_level(likelihood, impact)


def test_rank_risks():
    risks = [{"id": i, "likelihood": l, "impact": m} for i, l, m in
             (("d", 1, 1), ("c", 4, 3), ("b", 3, 4), ("a", 3, 4), ("e", 5, 5))]
    assert [risk["id"] for risk in rank_risks(risks)] == ["e", "a", "b", "c", "d"]
    assert risks[0]["id"] == "d"


def test_uncovered_components():
    assert uncovered_components(["model", "tools", "logs"], [{"component": "tools"}]) == ["model", "logs"]


def test_valid_register():
    minor = {**VALID, "id": "R-02", "likelihood": 2, "impact": 2, "treatment": "accept", "evidence": ""}
    assert check_register([VALID, minor]) == []


@pytest.mark.parametrize("changes, word", [
    ({"owner": " "}, "owner"), ({"impact": 6}, "impact"), ({"likelihood": "3"}, "likelihood"),
    ({"treatment": "ignore"}, "treatment"), ({"evidence": ""}, "evidence"),
    ({"likelihood": 5, "treatment": "accept"}, "accept"),
])
def test_invalid_risk(changes, word):
    problems = check_register([{**VALID, **changes}])
    assert len(problems) == 1 and "R-01" in problems[0] and word in problems[0]


def test_duplicate_and_missing_ids():
    assert len(check_register([VALID, VALID])) == 1
    assert any("row 1" in problem for problem in check_register([{**VALID, "id": ""}]))


def test_your_register():
    risks = json.loads(REGISTER.read_text(encoding="utf-8"))
    assert check_register(risks) == []
    assert len(risks) >= 8
    assert len({risk["component"] for risk in risks}) >= 3, "Cover more than one part of the system"
