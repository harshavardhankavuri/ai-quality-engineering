import httpx
import pytest
from pydantic import ValidationError

from assessment.smoke_runner import SmokeCheck, run_all, run_check


def handle(request):
    if request.url.path == "/slow":
        raise httpx.ReadTimeout("slow", request=request)
    if request.url.path == "/down":
        raise httpx.ConnectError("refused", request=request)
    return {
        "/health": httpx.Response(200, json={"status": "ok", "version": None}),
        "/text": httpx.Response(200, text="hello"),
        "/list": httpx.Response(200, json=[1]),
    }.get(request.url.path, httpx.Response(404, json={}))


@pytest.fixture
def client():
    return httpx.Client(transport=httpx.MockTransport(handle), base_url="http://mock.test")


@pytest.mark.parametrize("data", [
    {"name": "", "path": "/a"}, {"name": "a", "path": "a"}, {"name": "a"},
    {"name": "a", "path": "/a", "expected_status": 99}, {"name": "a", "path": "/a", "typo": 1},
])
def test_invalid_checks_are_rejected(data):
    with pytest.raises(ValidationError):
        SmokeCheck.model_validate(data)


@pytest.mark.parametrize("path, status, fields", [
    ("/health", 200, ["status", "version"]), ("/text", 200, []), ("/nowhere", 404, []),
])
def test_passing_checks(client, path, status, fields):
    check = SmokeCheck(name="x", path=path, expected_status=status, required_fields=fields)
    assert run_check(client, check) == {"name": "x", "passed": True, "reason": ""}


@pytest.mark.parametrize("path, fields, expected", [
    ("/nowhere", [], "404"), ("/health", ["status", "uptime"], "uptime"), ("/text", ["a"], ""),
    ("/list", ["a"], ""), ("/slow", [], "ReadTimeout"), ("/down", [], "ConnectError"),
])
def test_failing_checks_explain_why(client, path, fields, expected):
    result = run_check(client, SmokeCheck(name="x", path=path, required_fields=fields))
    assert result["passed"] is False
    assert result["reason"] and expected in result["reason"]


def test_one_failure_does_not_stop_the_rest(client):
    outcome = run_all(client, [SmokeCheck(name="a", path="/down"), SmokeCheck(name="b", path="/health")])
    assert [result["passed"] for result in outcome["results"]] == [False, True]
    assert outcome["exit_code"] == 1


def test_exit_codes(client):
    assert run_all(client, [SmokeCheck(name="b", path="/health")])["exit_code"] == 0
    assert run_all(client, [])["exit_code"] == 1
