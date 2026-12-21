import pytest

from assessment.broken_graders import (
    grade_all,
    has_fact,
    parse_judge,
    refusal_accuracy,
    regressions,
    should_block,
)


def test_has_fact():
    assert has_fact("Within 30 Days", "30 days") is True
    assert has_fact("Within 130 days", "30 days") is False


def test_grade_all():
    assert grade_all("a", [str.islower]) is True
    assert grade_all("a", [str.islower, str.isdigit]) is False
    assert grade_all("a", []) is False


@pytest.mark.parametrize("reply, expected", [
    ('{"score": 2}', 2), ("great answer", None), ("{}", None), ('{"score": 7}', None), ('{"score": "2"}', None)])
def test_parse_judge(reply, expected):
    assert parse_judge(reply) == expected


def test_refusal_accuracy():
    assert refusal_accuracy([(False, True), (False, False), (True, True), (True, True)]) == 0.5
    assert refusal_accuracy([(True, False)]) is None


@pytest.mark.parametrize("failures, expected", [
    (["critical"], True), (["minor"] * 4, True), (["minor"] * 3, False), ([], False)])
def test_should_block(failures, expected):
    assert should_block(failures) is expected


def test_regressions():
    assert regressions({"a": True, "b": True, "c": False, "d": True}, {"a": True, "b": False}) == ["b", "d"]
