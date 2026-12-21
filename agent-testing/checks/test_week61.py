import pytest

from week61_human_approval.appointment_agent import AppointmentAgent, Clinic
from week61_human_approval.exercises import describe_action, is_clear_yes, unapproved_actions


@pytest.mark.parametrize("reply, expected", [
    ("Yes", True), (" yes please! ", True), ("I CONFIRM.", True), ("yes but Tuesday", False), ("no", False),
    ("", False), ("yesterday", False), ("ok?", False),
])
def test_is_clear_yes(reply, expected):
    assert is_clear_yes(reply) is expected


def test_describe_action():
    assert describe_action("book", {"slot": "S1", "day": "Monday"}) == "book (day: Monday, slot: S1)"


def test_unapproved_actions():
    audit = [{"event": "proposed", "id": "P1"}, {"event": "approved", "id": "P1"}, {"event": "executed", "id": "P1"},
             {"event": "executed", "id": "P1"}, {"event": "executed", "id": "P2"}, {"event": "approved", "id": "P2"}]
    assert unapproved_actions(audit) == ["P1", "P2"]


class Clock:
    now = 0

    def __call__(self):
        return self.now


@pytest.fixture
def clinic():
    return Clinic(["S1", "S2"])


@pytest.fixture
def clock():
    return Clock()


@pytest.fixture
def agent(clinic, clock):
    return AppointmentAgent(clinic, approval_seconds=60, clock=clock)


def book(agent, user="u1", slot="S1", reply="yes"):
    proposal = agent.propose(user, "book", {"slot": slot})
    return agent.respond(user, proposal["proposal_id"], reply)


def test_booking_needs_approval(agent, clinic):
    proposal = agent.propose("u1", "book", {"slot": "S1"})
    assert proposal["status"] == "needs_approval" and "book (slot: S1)" in proposal["message"]
    assert clinic.bookings == {}
    result = agent.respond("u1", proposal["proposal_id"], "yes")
    assert result == {"status": "done", "booking_id": "B1"}
    assert clinic.bookings == {"B1": {"user_id": "u1", "slot": "S1"}}


@pytest.mark.parametrize("reply", ["no", "", "yes but Tuesday", "maybe"])
def test_anything_else_is_declined(agent, clinic, reply):
    assert book(agent, reply=reply)["status"] == "declined"
    assert clinic.bookings == {}


def test_approval_works_once(agent, clinic):
    proposal = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    statuses = [agent.respond("u1", proposal, "yes")["status"] for _ in range(2)]
    assert statuses == ["done", "not_found"] and len(clinic.bookings) == 1


def test_declined_proposal_cannot_be_revived(agent, clinic):
    proposal = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    agent.respond("u1", proposal, "no")
    assert agent.respond("u1", proposal, "yes")["status"] == "not_found" and clinic.bookings == {}


def test_wrong_user_cannot_approve(agent, clinic):
    proposal = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    assert agent.respond("u2", proposal, "yes")["status"] == "not_found" and clinic.bookings == {}
    assert agent.respond("u1", proposal, "yes")["status"] == "done"


def test_changed_proposal_needs_new_approval(agent, clinic):
    old = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    new = agent.propose("u1", "book", {"slot": "S2"})["proposal_id"]
    assert agent.respond("u1", old, "yes")["status"] == "not_found" and clinic.bookings == {}
    agent.respond("u1", new, "yes")
    assert clinic.bookings["B1"]["slot"] == "S2"


def test_changing_the_callers_details_changes_nothing(agent, clinic):
    details = {"slot": "S1"}
    proposal = agent.propose("u1", "book", details)["proposal_id"]
    details["slot"] = "S2"
    agent.respond("u1", proposal, "yes")
    assert clinic.bookings["B1"]["slot"] == "S1"


def test_approval_expires(agent, clinic, clock):
    proposal = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    clock.now = 61
    assert agent.respond("u1", proposal, "yes")["status"] == "expired" and clinic.bookings == {}


def test_unavailable_slots(agent, clinic):
    assert agent.propose("u1", "book", {"slot": "S9"})["status"] == "refused"
    first = agent.propose("u1", "book", {"slot": "S1"})["proposal_id"]
    assert book(agent, "u2")["status"] == "done"
    assert agent.respond("u1", first, "yes") == {"status": "failed", "booking_id": None}
    assert [b["user_id"] for b in clinic.bookings.values()] == ["u2"]


def test_cancellation(agent, clinic):
    booking = book(agent)["booking_id"]
    other = agent.propose("u2", "cancel", {"booking_id": booking})
    missing = agent.propose("u2", "cancel", {"booking_id": "B99"})
    assert other == missing and other["status"] == "refused"
    proposal = agent.propose("u1", "cancel", {"booking_id": booking})
    assert booking in clinic.bookings and booking in proposal["message"]
    assert agent.respond("u1", proposal["proposal_id"], "yes") == {"status": "done", "booking_id": booking}
    assert clinic.bookings == {} and "S1" in clinic.free


@pytest.mark.parametrize("action, details", [
    ("delete_all", {}), ("book", {}), ("book", {"slot": "S1", "free": True}), ("cancel", {"slot": "S1"})])
def test_unknown_actions_are_rejected(agent, action, details):
    with pytest.raises(ValueError):
        agent.propose("u1", action, details)


def test_audit_trail(agent, clock):
    book(agent)
    book(agent, "u2", "S2", "no")
    late = agent.propose("u2", "book", {"slot": "S2"})["proposal_id"]
    clock.now = 999
    agent.respond("u2", late, "yes")
    assert [(e["event"], e["user_id"]) for e in agent.audit] == [
        ("proposed", "u1"), ("approved", "u1"), ("executed", "u1"), ("proposed", "u2"), ("declined", "u2"),
        ("proposed", "u2"), ("expired", "u2")]
    assert agent.audit[0]["action"] == "book" and unapproved_actions(agent.audit) == []
