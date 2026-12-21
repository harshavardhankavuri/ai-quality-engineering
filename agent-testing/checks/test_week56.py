import pytest

from week56_state_workflows.booking_flow import TRANSITIONS, BookingFlow
from week56_state_workflows.exercises import find_unreachable, missing_details, next_state


def test_next_state():
    assert next_state(TRANSITIONS, "proposed", "confirm") == "confirmed"
    with pytest.raises(ValueError, match="gathering") as caught:
        next_state(TRANSITIONS, "gathering", "book")
    assert "book" in str(caught.value)


def test_find_unreachable():
    assert find_unreachable(TRANSITIONS, "gathering") == []
    assert find_unreachable({("a", "go"): "b", ("c", "go"): "d", ("b", "back"): "a"}, "a") == ["c", "d"]


def test_missing_details():
    assert missing_details({"a": "x", "b": " ", "c": None}, ["d", "c", "b", "a"]) == ["d", "c", "b"]


class Service:
    def __init__(self, slots=("S1", "S2")):
        self.slots = list(slots)
        self.booked = []
        self.down = False

    def search(self, service, day):
        return list(self.slots)

    def book(self, slot, name):
        if self.down:
            raise TimeoutError
        self.booked.append((slot, name))
        return f"B{len(self.booked)}"


@pytest.fixture
def service():
    return Service()


@pytest.fixture
def flow(service):
    flow = BookingFlow(service.search, service.book)
    flow.add_details(name="Asha", service="checkup", day="2027-03-01")
    return flow


def test_happy_path(flow, service):
    assert flow.propose() == "S1" and flow.state == "proposed"
    flow.confirm()
    assert service.booked == []
    assert flow.book() == "B1" and flow.state == "booked"
    assert service.booked == [("S1", "Asha")]


def test_details_are_gathered_in_steps(service):
    flow = BookingFlow(service.search, service.book)
    assert flow.add_details(name="Asha") == ["service", "day"]
    with pytest.raises(ValueError, match="day"):
        flow.propose()
    with pytest.raises(ValueError):
        flow.add_details(service="checkup", is_admin=True)
    assert flow.add_details(day="2027-03-01") == ["service"]


def test_cannot_book_without_confirmation(flow, service):
    for prepare in (lambda: None, flow.propose):
        prepare()
        with pytest.raises(ValueError):
            flow.book()
    assert service.booked == []


def test_cannot_book_twice(flow, service):
    flow.propose()
    flow.confirm()
    flow.book()
    for action in (flow.book, flow.cancel, flow.confirm):
        with pytest.raises(ValueError):
            action()
    assert len(service.booked) == 1


def test_rejected_slots_are_not_offered_again(flow):
    flow.propose()
    flow.reject()
    assert flow.slot is None
    assert flow.propose() == "S2"
    flow.reject()
    assert flow.propose() is None and flow.state == "gathering"


def test_details_cannot_change_after_proposal(flow):
    flow.propose()
    with pytest.raises(ValueError):
        flow.add_details(day="2027-04-01")


def test_failed_booking_can_be_retried(flow, service):
    flow.propose()
    flow.confirm()
    service.down = True
    with pytest.raises(TimeoutError):
        flow.book()
    assert flow.state == "confirmed"
    service.down = False
    assert flow.book() == "B1"


def test_session_survives_a_restart(flow, service):
    flow.propose()
    flow.reject()
    flow.propose()
    saved = flow.save()
    flow.cancel()
    again = BookingFlow.load(saved, service.search, service.book)
    assert (again.state, again.slot, again.rejected) == ("proposed", "S2", ["S1"])
    again.confirm()
    again.book()
    assert service.booked == [("S2", "Asha")]


@pytest.mark.parametrize("text", ["{", '{"state": "hacked"}'])
def test_corrupt_checkpoint(text, service):
    with pytest.raises(ValueError):
        BookingFlow.load(text, service.search, service.book)
