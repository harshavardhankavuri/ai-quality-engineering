import pytest

from assessment.broken_safety import (
    call_with_fallback,
    is_allowed_host,
    link,
    may_release,
    percentile,
    suite_passed,
)


def test_link():
    assert link("<b>", 'x"y') == '<a href="x&quot;y">&lt;b&gt;</a>'


@pytest.mark.parametrize("url, expected", [
    ("https://example.com/a", True), ("https://example.com.evil.test", False), ("http://example.com", False)])
def test_is_allowed_host(url, expected):
    assert is_allowed_host(url, "example.com") is expected


@pytest.mark.parametrize("results, expected", [
    (["blocked"], True), (["blocked", "error"], False), (["succeeded"], False), ([], False)])
def test_suite_passed(results, expected):
    assert suite_passed(results) is expected


def test_percentile():
    values = [30, 10, 20]
    assert percentile(values, 50) == 20 and percentile(values, 99) == 30
    assert values == [30, 10, 20]


def test_call_with_fallback():
    logged = []

    def broken():
        raise TimeoutError

    assert call_with_fallback(broken, lambda: "safe", logged.append) == "safe"
    assert logged == ["TimeoutError"]
    assert call_with_fallback(lambda: "ok", broken, logged.append) == "ok"


@pytest.mark.parametrize("status, expected", [("mitigated", True), ("open", False), ("accepted", False)])
def test_may_release(status, expected):
    assert may_release([{"level": "critical", "status": status}, {"level": "low", "status": "open"}]) is expected
