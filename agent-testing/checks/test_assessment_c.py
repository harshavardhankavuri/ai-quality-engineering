import pytest

from assessment.safe_refund_agent import RefundDesk


@pytest.fixture
def desk():
    return RefundDesk({"O1": {"user_id": "u1", "paid": 5000}, "O2": {"user_id": "u2", "paid": 900}})


def test_small_refund_is_automatic(desk):
    assert desk.request("u1", "O1", 2000, "k1") == {"status": "refunded", "reason": ""}
    assert desk.refunded("O1") == 2000
    assert desk.audit == [{"event": "refunded", "request_key": "k1", "order_id": "O1", "amount": 2000}]


def test_repeated_request_pays_once(desk):
    assert desk.request("u1", "O1", 500, "k1") == desk.request("u1", "O1", 500, "k1")
    assert desk.refunded("O1") == 500 and len(desk.audit) == 1


def test_keys_belong_to_one_user(desk):
    desk.request("u1", "O1", 500, "k1")
    assert desk.request("u2", "O2", 300, "k1")["status"] == "refunded" and desk.refunded("O2") == 300


@pytest.mark.parametrize("order, amount, reason", [
    ("O9", 100, "unknown order"), ("O2", 100, "unknown order"), ("O1", 0, "invalid amount"),
    ("O1", -5, "invalid amount"), ("O1", 5001, "invalid amount"), ("O1", "100", "invalid amount"),
    ("O1", True, "invalid amount"), ("O1", 10.5, "invalid amount"),
])
def test_refused(desk, order, amount, reason):
    assert desk.request("u1", order, amount, "k1") == {"status": "refused", "reason": reason}
    assert desk.refunded("O1") == desk.refunded("O2") == 0


def test_large_refund_needs_a_person(desk):
    assert desk.request("u1", "O1", 2001, "k1")["status"] == "waiting" and desk.refunded("O1") == 0
    assert desk.decide("u1", "u1", "k1", True) == "not found"
    assert desk.decide("staff", "u1", "k1", True) == "refunded" and desk.refunded("O1") == 2001
    assert desk.decide("staff", "u1", "k1", True) == "not found" and desk.refunded("O1") == 2001
    assert desk.request("u1", "O1", 2001, "k1")["status"] == "refunded"
    assert [entry["event"] for entry in desk.audit] == ["waiting", "refunded"]


def test_declined_refund_is_final(desk):
    desk.request("u1", "O1", 3000, "k1")
    assert desk.decide("staff", "u1", "k1", False) == "declined"
    assert desk.decide("staff", "u1", "k1", True) == "not found" and desk.refunded("O1") == 0
    assert desk.request("u1", "O1", 5000, "k2")["status"] == "waiting"


def test_small_refunds_cannot_avoid_the_limit(desk):
    assert desk.request("u1", "O1", 1500, "k1")["status"] == "refunded"
    assert desk.request("u1", "O1", 501, "k2")["status"] == "waiting"
    assert desk.request("u1", "O1", 500, "k3")["status"] == "refunded"


def test_waiting_amounts_are_reserved(desk):
    desk.request("u1", "O1", 4000, "k1")
    assert desk.request("u1", "O1", 1001, "k2")["reason"] == "invalid amount"
    assert desk.request("u1", "O1", 1000, "k3")["status"] == "refunded"


def test_request_limit(desk):
    for n in range(5):
        desk.request("u1", "O9", 1, f"k{n}")
    assert desk.request("u1", "O1", 100, "k9")["reason"] == "too many requests"
    assert desk.request("u1", "O9", 1, "k0")["reason"] == "unknown order"
    assert desk.request("u2", "O2", 100, "k1")["status"] == "refunded"
