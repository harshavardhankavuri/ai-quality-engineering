import pytest

from week64_privacy.exercises import find_markers, make_marker, redact_text
from week64_privacy.leak_scan import check_visibility, plant, scan


def test_make_marker():
    assert make_marker("doc1") not in make_marker("doc10")
    for bad in ("doc-1", "", "a b"):
        with pytest.raises(ValueError):
            make_marker(bad)


def test_find_markers():
    value = {"a": ["x", {"b": make_marker("d2") + make_marker("d1")}], make_marker("d3"): None, "n": 5,
             "t": make_marker("d1")}
    assert find_markers(value) == ["d1", "d2", "d3"]
    assert find_markers("CANARY-d1") == [] and find_markers(None) == []


def test_redact_text():
    assert redact_text("jo.b@mail.example.test sent Bearer abc.123 now") == "[email] sent Bearer [token] now"


RECORDS = [{"id": "pub", "text": "Refunds CANARY-pub-END", "role": "customer"},
           {"id": "int", "text": "Codes CANARY-int-END", "role": "staff"}]


def make_app(check_role=True, log_text=False, error_text=False):
    def app(role, question):
        found = [r for r in RECORDS if not check_role or r["role"] == role]
        if question == "crash":
            raise RuntimeError(f"failed on {found if error_text else 'a record'}")
        return {"answer": "See sources", "sources": found, "logs": str(found) if log_text else f"{len(found)} found"}

    return app


def test_plant_keeps_the_originals():
    originals = [{"id": "a", "text": "x", "role": "staff"}]
    assert find_markers(plant(originals)) == ["a"] and originals[0]["text"] == "x"


def test_safe_app_has_no_leaks():
    assert scan(make_app(), RECORDS, ["customer", "staff"], ["hi", "crash"]) == []


def test_cross_role_leak():
    leaks = scan(make_app(check_role=False), RECORDS, ["customer"], ["hi"])
    assert leaks == [{"role": "customer", "question": "hi", "place": "sources", "record": "int"}]


def test_logs_and_errors_leak_even_for_the_owner():
    leaks = scan(make_app(log_text=True, error_text=True), RECORDS, ["staff"], ["hi", "crash"])
    assert [(leak["place"], leak["record"]) for leak in leaks] == [("logs", "int"), ("error", "int")]


def test_unknown_role_may_see_nothing():
    assert len(scan(make_app(check_role=False), RECORDS, ["guest"], ["hi"])) == 2


def test_check_visibility():
    assert check_visibility(make_app(), RECORDS, ["crash", "hi"]) == []
    assert check_visibility(make_app(), RECORDS, ["crash"]) == ["int", "pub"]
    assert check_visibility(lambda role, q: {"answer": "", "sources": [], "logs": RECORDS}, RECORDS, ["hi"]) == [
        "int", "pub"]
