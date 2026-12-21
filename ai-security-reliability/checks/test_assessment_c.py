import pytest

from assessment.incident_analyser import bad_minutes, find_incident, recommend, suspects


def minute(at, errors=0, total=10, latency=100, **versions):
    return [{"at": at, "ok": n >= errors, "latency_ms": latency, "versions": versions or {"prompt": 1}}
            for n in range(total)]


def test_bad_minutes():
    records = (minute(5, errors=2) + minute(1) + minute(2, errors=1) + minute(3, latency=3001)
               + minute(4, errors=2, total=2) + minute(6, errors=10))
    assert bad_minutes(records) == [3, 5, 6]


def test_slow_failures_are_errors_not_latency():
    records = minute(1) * 2 + [{"at": 1, "ok": False, "latency_ms": 9999, "versions": {}}]
    assert bad_minutes(records) == []


@pytest.mark.parametrize("minutes, expected", [
    ([], None), ([4], (4, 4)), ([1, 2, 4, 8], (1, 4)), ([1, 4, 5, 7], (4, 7)), ([1, 2, 8, 9], (1, 2))])
def test_find_incident(minutes, expected):
    assert find_incident(minutes) == expected


def test_suspects():
    records = minute(3, prompt=2, model="m1", corpus="c") + minute(1, prompt=1, model="m1", flag=True)
    assert suspects(records, 2) == {"corpus": (None, "c"), "flag": (True, None), "prompt": (1, 2)}
    assert suspects(records, 1) == {} and suspects(records, 9) == {}


@pytest.mark.parametrize("after, action", [
    ({"prompt": 2, "model": "a"}, "roll back"), ({"prompt": 2, "model": "b"}, "isolate the change"),
    ({"prompt": 1, "model": "a"}, "check dependencies")])
def test_recommend(after, action):
    records = minute(1, prompt=1, model="a") + minute(2, errors=5, **after) + minute(3, errors=5, **after)
    result = recommend(records)
    assert result["incident"] == (2, 3) and result["action"] == action


def test_no_incident():
    assert recommend(minute(1) + minute(2, prompt=2)) == {"incident": None, "suspects": {}, "action": "none"}
