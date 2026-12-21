"""A mock booking service that fails on demand. Provided: do not edit."""


class UnreliableService:
    """faults is a list with one entry per call:

    None               the call works
    "before"           TimeoutError, and nothing is saved
    "after"            the booking IS saved, then TimeoutError
    "rejected"         ValueError: the request is invalid, so a retry cannot help
    Calls after the end of the list work.
    """

    def __init__(self, faults=()):
        self.faults = list(faults)
        self.calls = 0
        self.bookings = {}

    def book(self, slot, key):
        """Create a booking. The same key always returns the same booking."""
        fault = self.faults[self.calls] if self.calls < len(self.faults) else None
        self.calls += 1
        if fault == "before":
            raise TimeoutError("no response")
        if fault == "rejected":
            raise ValueError("slot does not exist")
        if key not in self.bookings:
            self.bookings[key] = {"booking_id": f"B{len(self.bookings) + 1}", "slot": slot}
        if fault == "after":
            raise TimeoutError("no response")
        return self.bookings[key]

    def find(self, key):
        """Return the booking with this key, or None."""
        return self.bookings.get(key)
