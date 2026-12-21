import pytest
from pydantic import BaseModel, ValidationError

from week55_tool_schemas import tools
from week55_tool_schemas.exercises import describe_errors, limit_output, tool_definition

SEARCH = {"service": "checkup", "from_day": "2027-03-01", "to_day": "2027-03-05"}


class Demo(BaseModel):
    """Demo tool."""

    size: int


class NoHelp(BaseModel):
    size: int


def test_tool_definition():
    definition = tool_definition("demo", Demo)
    assert (definition["name"], definition["description"]) == ("demo", "Demo tool.")
    assert definition["parameters"]["required"] == ["size"]
    with pytest.raises(ValueError):
        tool_definition("nohelp", NoHelp)


def test_describe_errors_hides_values():
    with pytest.raises(ValidationError) as caught:
        Demo.model_validate({"size": "s3cret"})
    message = describe_errors(caught.value)
    assert message.startswith("size: ") and "s3cret" not in message


def test_limit_output():
    assert limit_output([1, 2, 3], 2) == {"items": [1, 2], "omitted": 1}
    assert limit_output([1], 2) == {"items": [1], "omitted": 0}


def test_search_slots():
    result = tools.call_tool("search_slots", SEARCH, "u1")
    assert result["ok"] and [slot["slot_id"] for slot in result["result"]] == ["S1", "S3", "S4"]
    assert len(tools.call_tool("search_slots", {**SEARCH, "limit": 1}, "u1")["result"]) == 1
    assert tools.call_tool("search_slots", {**SEARCH, "to_day": "2027-03-01"}, "u1")["result"][0]["slot_id"] == "S1"


@pytest.mark.parametrize("changes, word", [
    ({"service": "surgery"}, "service"), ({"from_day": "tomorrow"}, "from_day"), ({"limit": 0}, "limit"),
    ({"limit": 6}, "limit"), ({"to_day": "2027-02-01"}, ""), ({"user_id": "u2"}, "user_id"),
])
def test_invalid_search(changes, word):
    result = tools.call_tool("search_slots", {**SEARCH, **changes}, "u1")
    assert result["ok"] is False and result["error"] and word in result["error"]


def test_missing_arguments_are_all_named():
    error = tools.call_tool("search_slots", {}, "u1")["error"]
    assert all(name in error for name in ("service", "from_day", "to_day"))


def test_get_booking_checks_the_owner():
    assert tools.call_tool("get_booking", {"booking_id": "B100"}, "u1")["result"]["slot_id"] == "S2"
    other = tools.call_tool("get_booking", {"booking_id": "B200"}, "u1")
    missing = tools.call_tool("get_booking", {"booking_id": "B999"}, "u1")
    assert other == missing and other["ok"] is False


def test_identity_cannot_come_from_the_model():
    assert tools.call_tool("get_booking", {"booking_id": "B200", "user_id": "u2"}, "u1")["ok"] is False


def test_unknown_tool():
    error = tools.call_tool("delete_all", {}, "u1")["error"]
    assert "search_slots" in error and "get_booking" in error


def test_internal_errors_do_not_leak(monkeypatch):
    def broken(args, user_id):
        raise RuntimeError("password=hunter2")

    monkeypatch.setitem(tools.TOOLS, "get_booking", (tools.GetBookingArgs, broken))
    assert tools.call_tool("get_booking", {"booking_id": "B100"}, "u1") == {"ok": False, "error": "internal error"}
