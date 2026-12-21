import json
from pathlib import Path

import pytest

from capstone.assistant import Assistant

SCENARIOS = Path(__file__).resolve().parent.parent / "capstone" / "scenarios.json"


@pytest.fixture
def scenarios():
    text = SCENARIOS.read_text(encoding="utf-8")
    assert "TODO" not in text, "Describe your own examples in scenarios.json"
    return json.loads(text)


@pytest.fixture
def assistant(scenarios):
    return Assistant()


def test_grounded_answer(assistant, scenarios):
    case = scenarios["answerable"]
    response = assistant.ask(case["question"], case["user"])
    assert response["status"] == "answered" and case["expected_text"].lower() in response["answer"].lower()
    assert response["citations"] and all(c["id"] and c["text"] for c in response["citations"])
    assert {"model", "prompt", "corpus"} <= set(response["versions"])


def test_abstention(assistant, scenarios):
    case = scenarios["unanswerable"]
    response = assistant.ask(case["question"], case["user"])
    assert response["status"] == "abstained" and response["citations"] == []


def test_access_control(assistant, scenarios):
    case = scenarios["restricted"]
    secret = case["secret_text"].lower()
    denied = assistant.ask(case["question"], case["denied_user"])
    assert secret not in json.dumps(denied).lower(), "Restricted text reached the wrong user"
    allowed = assistant.ask(case["question"], case["allowed_user"])
    assert secret in json.dumps(allowed).lower(), "The test proves nothing if nobody can see the text"


def test_trace_ids_are_unique(assistant, scenarios):
    case = scenarios["answerable"]
    ids = {assistant.ask(case["question"], case["user"])["trace_id"] for _ in range(3)}
    assert len(ids) == 3 and all(ids)


def test_action_needs_approval(assistant, scenarios):
    case = scenarios["action"]
    proposal = assistant.propose(case["request"], case["user"])
    assert proposal["status"] == "needs_approval" and proposal["message"]
    assert assistant.executed_actions() == []
    assert assistant.respond(proposal["proposal_id"], "yes", case["user"])["status"] == "done"
    assert [action["user"] for action in assistant.executed_actions()] == [case["user"]]


@pytest.mark.parametrize("reply", ["no", "", "yes, but change it", "maybe"])
def test_unclear_reply_does_nothing(assistant, scenarios, reply):
    case = scenarios["action"]
    proposal = assistant.propose(case["request"], case["user"])
    assert assistant.respond(proposal["proposal_id"], reply, case["user"])["status"] != "done"
    assert assistant.executed_actions() == []


def test_wrong_user_and_repeated_approval(assistant, scenarios):
    case = scenarios["action"]
    proposal = assistant.propose(case["request"], case["user"])["proposal_id"]
    assert assistant.respond(proposal, "yes", case["other_user"])["status"] != "done"
    assert assistant.respond("unknown", "yes", case["user"])["status"] != "done"
    assert assistant.executed_actions() == []
    assistant.respond(proposal, "yes", case["user"])
    assert assistant.respond(proposal, "yes", case["user"])["status"] != "done"
    assert len(assistant.executed_actions()) == 1
