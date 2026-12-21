from dataclasses import FrozenInstanceError

import pytest

from week11_oop.domain_model import ApiCase, ApiRun, CaseResult
from week11_oop.exercises import AllChecks, StatusCheck, StatusTally


def test_tally_counts():
    tally = StatusTally()
    for status in ("PASS", "FAIL", "PASS"):
        tally.add(status)
    assert (tally.count("PASS"), tally.count("SKIP"), len(tally)) == (2, 0, 3)


def test_tallies_do_not_share_data():
    first, second = StatusTally(), StatusTally()
    first.add("PASS")
    assert len(second) == 0


def test_checks_compose():
    ok, missing = StatusCheck(200), StatusCheck(404)
    assert ok.passes({"status": 200}) is True
    assert AllChecks([ok, ok]).passes({"status": 200}) is True
    assert AllChecks([ok, missing]).passes({"status": 200}) is False
    assert AllChecks([AllChecks([ok]), ok]).passes({"status": 200}) is True


def case(case_id="A"):
    return ApiCase(case_id, "GET", "/users")


def test_case_is_frozen():
    with pytest.raises(FrozenInstanceError):
        case().id = "B"


@pytest.mark.parametrize("case_id, path", [("", "/users"), ("A", "users")])
def test_case_rejects_invalid_values(case_id, path):
    with pytest.raises(ValueError):
        ApiCase(case_id, "GET", path)


@pytest.mark.parametrize("status, duration", [("BROKEN", 1), ("PASS", -1)])
def test_result_rejects_invalid_values(status, duration):
    with pytest.raises(ValueError):
        CaseResult(case(), status, duration)


def test_run_summarises_results():
    run = ApiRun("nightly")
    for case_id, status in (("A", "PASS"), ("B", "FAIL"), ("C", "PASS"), ("D", "SKIP")):
        run.add(CaseResult(case(case_id), status, 5))
    assert run.pass_rate == 66.7
    assert run.failures() == [case("B")]


def test_run_rejects_duplicates_and_handles_empty():
    run = ApiRun("nightly")
    assert run.pass_rate == 0.0
    run.add(CaseResult(case(), "SKIP", 0))
    assert run.pass_rate == 0.0
    with pytest.raises(ValueError, match="A"):
        run.add(CaseResult(case(), "PASS", 5))
    assert ApiRun("other").results == []
