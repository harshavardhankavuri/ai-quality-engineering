"""Week 61 assignment: an appointment agent that never acts without approval.

Check your work:
    python -m pytest checks/test_week61.py
"""

import itertools
import time

try:
    from week61_human_approval.exercises import describe_action, is_clear_yes
except ModuleNotFoundError:  # when this file is run directly
    from exercises import describe_action, is_clear_yes


class Clinic:
    """A mock clinic. Provided: do not change it."""

    def __init__(self, slots):
        self.free = set(slots)
        self.bookings = {}
        self._numbers = itertools.count(1)

    def book(self, user_id, slot):
        if slot not in self.free:
            raise LookupError("slot is not available")
        self.free.remove(slot)
        booking_id = f"B{next(self._numbers)}"
        self.bookings[booking_id] = {"user_id": user_id, "slot": slot}
        return booking_id

    def cancel(self, booking_id):
        self.free.add(self.bookings.pop(booking_id)["slot"])


class AppointmentAgent:
    """Proposes an action, waits for approval, then runs it exactly once."""

    def __init__(self, clinic, approval_seconds=300, clock=time.time):
        """Start with no pending proposals. self.audit is a list, oldest first."""
        raise NotImplementedError

    def propose(self, user_id, action, details):
        """Prepare an action without running it. Return {"status", "proposal_id", "message"}.

        action is "book" with {"slot"}, or "cancel" with {"booking_id"}. Any other
        action, or other details, raise ValueError.

        "refused": the slot is not free, or the booking does not exist or belongs to
        someone else (use the same message for both). proposal_id is None.
        "needs_approval": the message contains describe_action(action, details). Only
        the newest proposal of a user can be approved, so this replaces any older one.
        """
        raise NotImplementedError

    def respond(self, user_id, proposal_id, reply):
        """Handle the user's reply. Return {"status", "booking_id"}.

        "not_found"  no such proposal for THIS user, or it was already used or replaced
        "expired"    more than approval_seconds have passed
        "declined"   the reply is not a clear yes
        "failed"     approved, but the clinic raised an error (for example, the slot was
                     taken in the meantime)
        "done"       the action ran. booking_id is the booking; it is None for the others.
        Each proposal can be answered only once, whatever the outcome.

        Audit {"event", "id", "user_id", "action"}. propose() adds "proposed" when it
        needs approval. respond() adds "approved" and then "executed" or "failed", or
        else "declined" or "expired". "not_found" adds nothing.
        """
        raise NotImplementedError
