"""Phase 7 assessment, part C: build something new.

A refund desk lets an agent give small refunds. Larger ones need a person. Every rule is
enforced in code, whatever the model asks for. Amounts are whole pence.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""


class RefundDesk:
    """Handles refund requests for orders.

    orders maps an order ID to {"user_id", "paid"}.
    """

    def __init__(self, orders, auto_limit=2000, max_requests=5):
        """Start with nothing refunded. self.audit is a list of events, oldest first."""
        raise NotImplementedError

    def refunded(self, order_id):
        """Return the total paid back for an order so far."""
        raise NotImplementedError

    def request(self, user_id, order_id, amount, request_key):
        """Ask for a refund. Return {"status", "reason"}. reason is "" when there is none.

        Check in this order:
        1. A request_key seen before from the same user returns the first result again and
           does nothing else.
        2. "refused", "too many requests": the user already made max_requests requests,
           counting every request that was not a repeat.
        3. "refused", "unknown order": no such order, or it belongs to someone else.
        4. "refused", "invalid amount": not an int above 0 (True is not a number here), or
           more than what is left to refund, including amounts that wait for approval.
        5. "waiting": above auto_limit, counting what was already refunded on the order, so
           that several small refunds cannot avoid the limit.
        6. "refunded": pay it now.

        Audit every new request: {"event": status, "request_key", "order_id", "amount"}.
        """
        raise NotImplementedError

    def decide(self, staff_id, user_id, request_key, approve):
        """A member of staff approves or declines a waiting request. Return the new status.

        "refunded" or "declined". Return "not found" if nothing is waiting, or if
        staff_id is the same as user_id: nobody may approve their own refund. A decision
        is final, and repeating the request returns the new status. Audit the new status.
        """
        raise NotImplementedError
