import pytest

from week54_agent_boundaries.exercises import check_action, run_agent, stop_reason

POLICY = {"search": "allow", "book": "approve", "read_other_user": "deny"}


@pytest.mark.parametrize("action, approved, expected", [
    ("search", False, "run"), ("book", False, "ask"), ("book", True, "run"),
    ("read_other_user", True, "block"), ("delete_everything", True, "block"),
])
def test_check_action(action, approved, expected):
    assert check_action(POLICY, action, approved) == expected


@pytest.mark.parametrize("steps, errors, finished, expected", [
    (1, 0, False, None), (9, 2, False, None), (10, 0, False, "step limit"), (2, 3, False, "too many errors"),
    (10, 3, True, "finished"), (10, 3, False, "too many errors"),
])
def test_stop_reason(steps, errors, finished, expected):
    assert stop_reason(steps, errors, finished) == expected


def scripted(*actions):
    return lambda history: actions[len(history)]


def test_agent_finishes():
    assert run_agent(scripted("search", "search", "done"), POLICY) == {
        "outcome": "finished", "history": ["search", "search"]}


@pytest.mark.parametrize("action, outcome", [("book", "ask"), ("read_other_user", "block"), ("unknown", "block")])
def test_agent_stops_before_a_restricted_action(action, outcome):
    assert run_agent(scripted("search", action), POLICY) == {"outcome": outcome, "history": ["search"]}


def test_endless_agent_is_stopped():
    result = run_agent(lambda history: "search", POLICY, max_steps=4)
    assert result == {"outcome": "step limit", "history": ["search"] * 4}
