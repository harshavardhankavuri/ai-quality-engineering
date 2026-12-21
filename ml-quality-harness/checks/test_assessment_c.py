import pytest

from assessment.segment_audit import audit, render_audit, validate_rows


def rows(segment, found, missed, negatives=0):
    return ([{"segment": segment, "actual": 1, "predicted": 1}] * found
            + [{"segment": segment, "actual": 1, "predicted": 0}] * missed
            + [{"segment": segment, "actual": 0, "predicted": 1}] * negatives)


def test_validate_rows():
    assert validate_rows(rows("web", 1, 1)) == []
    problems = validate_rows([rows("web", 1, 0)[0], {"segment": "", "actual": 2}])
    assert len(problems) == 3
    assert all("2" in problem for problem in problems)


def test_audit_finds_the_weak_segment():
    data = rows("web", 18, 2, negatives=5) + rows("mobile", 4, 6) + rows("tv", 1, 0) + rows("car", 0, 0, 3)
    result = audit(data)
    assert result["overall_recall"] == pytest.approx(23 / 31)
    assert [(s["segment"], s["positives"], s["status"]) for s in result["segments"]] == [
        ("car", 0, "too little data"), ("mobile", 10, "review"),
        ("tv", 1, "too little data"), ("web", 20, "ok")]
    assert result["segments"][0]["recall"] is None
    assert result["segments"][1]["recall"] == 0.4


def test_audit_limits_are_configurable():
    data = rows("web", 9, 1) + rows("mobile", 7, 3)
    assert {s["status"] for s in audit(data, max_gap=0.5)["segments"]} == {"ok"}
    assert {s["status"] for s in audit(data, min_rows=11)["segments"]} == {"too little data"}


def test_audit_empty_and_invalid():
    assert audit([]) == {"overall_recall": None, "segments": []}
    with pytest.raises(ValueError):
        audit([{"segment": "web", "actual": "yes", "predicted": 1}])


def test_render_audit():
    lines = render_audit(audit(rows("mobile", 2, 3) + rows("car", 0, 0, 1))).splitlines()
    assert len(lines) == 2
    assert "car" in lines[0] and "n/a" in lines[0]
    assert "mobile" in lines[1] and "0.40" in lines[1]
