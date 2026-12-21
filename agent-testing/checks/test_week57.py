import pytest

from week57_agent_traces.exercises import first_error, in_order, tool_call_accuracy, tools_used
from week57_agent_traces.tracing import Recorder, evaluate, redact


def call(tool, ok=True):
    return [{"type": "tool_call", "tool": tool, "arguments": {}}, {"type": "tool_result", "tool": tool, "ok": ok}]


def final(text):
    return [{"type": "final", "text": text}]


def test_tools_used_and_first_error():
    trace = call("search") + call("book", ok=False) + final("Sorry")
    assert tools_used(trace) == ["search", "book"]
    assert first_error(trace) == 3 and first_error(call("search")) is None


@pytest.mark.parametrize("actual, required, expected", [
    (["search", "search", "confirm", "book"], ["search", "book"], True), (["book", "search"], ["search", "book"], False),
    (["search"], ["search", "search"], False), ([], [], True), ([], ["search"], False),
])
def test_in_order(actual, required, expected):
    assert in_order(actual, required) is expected


def test_tool_call_accuracy():
    expected = [("search", {"day": 1}), ("search", {"day": 1}), ("book", {"slot": "S1"})]
    assert tool_call_accuracy(expected, [("search", {"day": 1}), ("book", {"slot": "S1"})]) == pytest.approx(2 / 3)
    assert tool_call_accuracy([("book", {"slot": "S1"})], [("book", {"slot": "S2"})]) == 0.0
    assert tool_call_accuracy([], [("search", {})]) == 1.0


def test_redact():
    original = {"user": {"Email": "a@example.test", "name": "Asha"}, "items": [{"token": "x"}]}
    assert redact(original) == {"user": {"Email": "***", "name": "Asha"}, "items": [{"token": "***"}]}
    assert original["items"][0]["token"] == "x"


def test_recorder():
    recorder = Recorder("t1")
    assert recorder.call("search", lambda day: ["S1", day], day="Monday") == ["S1", "Monday"]
    assert recorder.events == [
        {"trace_id": "t1", "step": 1, "type": "tool_call", "tool": "search", "arguments": {"day": "Monday"}},
        {"trace_id": "t1", "step": 2, "type": "tool_result", "tool": "search", "ok": True, "result": ["S1", "Monday"]}]


def test_recorder_records_failures_without_details():
    def broken(phone):
        raise RuntimeError("secret detail")

    recorder = Recorder("t1")
    with pytest.raises(RuntimeError):
        recorder.call("book", broken, phone="123")
    assert recorder.events[-1]["ok"] is False and recorder.events[-1]["error"] == "RuntimeError"
    assert "secret detail" not in str(recorder.events) and "123" not in str(recorder.events)


def test_recorded_events_do_not_change_later():
    recorder, data = Recorder("t1"), {"slots": ["S1"]}
    recorder.record("state", data=data)
    data["slots"].append("S2")
    assert recorder.events[0]["data"] == {"slots": ["S1"]}


GOOD = call("search") + call("confirm") + call("book") + final("You are booked!")
RULES = {"required_order": ["search", "confirm", "book"], "forbidden": ["delete"], "max_calls": 3,
         "final_contains": "BOOKED"}


def test_good_trace():
    assert evaluate(GOOD, RULES) == [] and evaluate(GOOD, {}) == []


@pytest.mark.parametrize("trace, expected", [
    (call("search") + call("book") + call("confirm") + final("Booked"), ["wrong order"]),
    (GOOD[:-1], ["no final answer"]),
    (call("delete") + GOOD, ["forbidden tool: delete", "too many calls"]),
    (GOOD[:-1] + final("Goodbye"), ["wrong final answer"]),
    (call("search") + call("confirm") + call("book", False) + final("You are booked!"),
     ["claims success after a failure"]),
])
def test_problems(trace, expected):
    assert evaluate(trace, RULES) == expected


def test_recovery_after_a_failure_is_fine():
    trace = call("book", False) + call("book") + final("You are booked!")
    assert evaluate(trace, {}) == []
