"""Week 56 assignment: a booking flow with explicit states and checkpoints.

    gathering --(all details known, slots found)--> proposed
    proposed  --confirm--> confirmed      proposed --reject--> gathering
    confirmed --book--> booked
    any state except booked --cancel--> cancelled

Check your work:
    python -m pytest checks/test_week56.py
"""

import json

try:
    from week56_state_workflows.exercises import missing_details, next_state
except ModuleNotFoundError:  # when this file is run directly
    from exercises import missing_details, next_state

REQUIRED = ("name", "service", "day")
TRANSITIONS = {
    ("gathering", "propose"): "proposed",
    ("proposed", "confirm"): "confirmed",
    ("proposed", "reject"): "gathering",
    ("confirmed", "book"): "booked",
    ("gathering", "cancel"): "cancelled",
    ("proposed", "cancel"): "cancelled",
    ("confirmed", "cancel"): "cancelled",
}


class BookingFlow:
    """One booking session.

    search(service, day) returns a list of free slot IDs.
    book(slot_id, name) returns a booking ID.
    """

    def __init__(self, search, book):
        self._search = search
        self._book = book
        self.state = "gathering"
        self.details = {}
        self.slot = None
        self.rejected = []
        self.booking_id = None

    def add_details(self, **details):
        """Save the details and return the names that are still missing.

        Only allowed while gathering; otherwise raise ValueError. A name that is not
        in REQUIRED also raises ValueError, and then nothing is saved.
        """
        raise NotImplementedError

    def propose(self):
        """Propose the first free slot that the user has not rejected, and return it.

        Raise ValueError if details are missing or the state is wrong. If no slot is
        left, return None and keep gathering.
        """
        raise NotImplementedError

    def confirm(self):
        """Record that the user accepted the proposed slot."""
        raise NotImplementedError

    def reject(self):
        """Remember that the user refused this slot, clear it and gather again."""
        raise NotImplementedError

    def book(self):
        """Book the confirmed slot and return the booking ID.

        If the booking service raises, stay in "confirmed" so that it can be tried
        again, and let the error through.
        """
        raise NotImplementedError

    def cancel(self):
        """Stop the session and clear the slot. A finished booking cannot be cancelled here."""
        raise NotImplementedError

    def save(self):
        """Return the whole session as JSON text."""
        raise NotImplementedError

    @classmethod
    def load(cls, text, search, book):
        """Return a flow that continues from the saved text.

        Corrupt text, or a state that does not exist, raises ValueError.
        """
        raise NotImplementedError
