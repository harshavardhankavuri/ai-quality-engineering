from datetime import date

import pytest

from assessment.corpus_audit import audit, check_document, find_conflicts

TODAY = date(2026, 6, 1)


def doc(source="a", text="Return within 30 days", topic="returns", **changes):
    return {"source": source, "topic": topic, "text": text, "updated": "2026-01-01", "role": "customer", **changes}


@pytest.mark.parametrize("changes, expected", [
    ({}, []), ({"text": ""}, ["missing:text"]), ({"role": "boss"}, ["unknown role"]),
    ({"updated": "2026-02-30"}, ["invalid date"]), ({"updated": "2026-06-02"}, ["future date"]),
    ({"updated": "2025-06-01"}, []), ({"updated": "2025-05-31"}, ["stale"]),
    ({"role": None, "updated": "soon"}, ["invalid date", "missing:role"]),
])
def test_check_document(changes, expected):
    assert check_document(doc(**changes), TODAY) == expected


def test_find_conflicts():
    documents = [doc("b", "Return within 60 Days. Costs 6 pounds"), doc("a", "Return in 30 days for 6 pounds"),
                 doc("c", "Arrives in 3 days", topic="delivery")]
    assert find_conflicts(documents) == [
        {"topic": "returns", "unit": "day", "values": ["30", "60"], "sources": ["a", "b"]}]


def test_one_document_may_use_several_numbers():
    assert find_conflicts([doc("a", "Standard 3 days, express 1 day")]) == []
    assert find_conflicts([doc("a", "3 days or 1 day"), doc("b", "1 day or 3 days")]) == []


def test_audit():
    assert audit([doc("a"), doc("b")], TODAY) == {"ready": True, "problems": {}, "conflicts": []}
    result = audit([doc("a"), doc("b", "Return within 60 days", updated="2020-01-01"), doc(None)], TODAY)
    assert result["ready"] is False and result["conflicts"] == []
    assert result["problems"] == {"b": ["stale"], "unknown": ["missing:source"]}
    assert audit([doc("a"), doc("b", "Return within 60 days")], TODAY)["ready"] is False
    assert audit([], TODAY)["ready"] is False
