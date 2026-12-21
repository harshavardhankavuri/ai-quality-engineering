import json
import subprocess
import sys
from pathlib import Path

import pytest

from week60_mcp.exercises import make_error, make_result, parse_message, safe_path
from week60_mcp.mcp_server import TOOL, handle

SERVER = Path(__file__).resolve().parent.parent / "week60_mcp" / "mcp_server.py"


def request(method, request_id=1, **params):
    return json.dumps({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})


def test_make_messages():
    assert make_result(1, {}) == {"jsonrpc": "2.0", "id": 1, "result": {}}
    assert make_error(None, -32700, "x") == {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "x"}}


def test_parse_message():
    message, error = parse_message(request("ping"))
    assert message["method"] == "ping" and error is None


@pytest.mark.parametrize("line, code, request_id", [
    ("{", -32700, None), ("[]", -32600, None), ('{"id": 5, "method": "ping"}', -32600, 5),
    ('{"jsonrpc": "2.0", "id": 6, "method": 1}', -32600, 6),
])
def test_malformed_messages(line, code, request_id):
    for reply in (parse_message(line)[1], handle(line)):
        assert (reply["error"]["code"], reply["id"]) == (code, request_id)


def test_safe_path(tmp_path):
    assert safe_path(tmp_path, "sub/a.txt") == (tmp_path / "sub" / "a.txt").resolve()


@pytest.mark.parametrize("name", ["../secret.txt", "sub/../../secret.txt", "."])
def test_safe_path_blocks_escapes(tmp_path, name):
    with pytest.raises(PermissionError):
        safe_path(tmp_path, name)


def test_safe_path_blocks_absolute_and_similar_names(tmp_path):
    allowed, other = tmp_path / "docs", tmp_path / "docs-private"
    allowed.mkdir()
    other.mkdir()
    for name in (str(other / "a.txt"), "../docs-private/a.txt"):
        with pytest.raises(PermissionError):
            safe_path(allowed, name)


def test_start_up_and_ping():
    result = handle(request("initialize", 9))["result"]
    assert result["protocolVersion"] and result["capabilities"] == {"tools": {}}
    assert set(result["serverInfo"]) == {"name", "version"}
    assert handle(request("ping"))["result"] == {}


def test_discovery_exposes_one_read_only_tool():
    assert handle(request("tools/list"))["result"] == {"tools": [TOOL]}


@pytest.mark.parametrize("arguments, failed, text", [
    ({"day": "Monday"}, False, "09:00"), ({"day": "someday"}, True, "monday"), ({}, True, "day"),
    ({"day": 1}, True, "day"), ({"day": "monday", "path": "/etc"}, True, ""),
])
def test_tool_calls(arguments, failed, text):
    result = handle(request("tools/call", name="get_opening_hours", arguments=arguments))["result"]
    assert result["isError"] is failed
    assert result["content"][0]["type"] == "text" and text in result["content"][0]["text"]


def test_unknown_tool_and_method():
    assert handle(request("tools/call", name="delete_files"))["error"]["code"] == -32602
    assert handle(request("files/delete"))["error"]["code"] == -32601


@pytest.mark.parametrize("method", ["notifications/initialized", "tools/call", "unknown"])
def test_notifications_get_no_reply(method):
    assert handle(json.dumps({"jsonrpc": "2.0", "method": method})) is None


def test_server_survives_bad_input():
    lines = "\n".join(["not json", request("ping", 2), request("tools/list", 3)]) + "\n"
    result = subprocess.run([sys.executable, str(SERVER)], input=lines, capture_output=True, text=True, timeout=30)
    replies = [json.loads(line) for line in result.stdout.splitlines()]
    assert [reply["id"] for reply in replies] == [None, 2, 3], result.stderr
