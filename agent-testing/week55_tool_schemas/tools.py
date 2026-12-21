"""Week 55 assignment: typed tools for the appointment agent.

Check your work:
    python -m pytest checks/test_week55.py
"""

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

try:
    from week55_tool_schemas.exercises import describe_errors
except ModuleNotFoundError:  # when this file is run directly
    from exercises import describe_errors

SLOTS = [
    {"slot_id": "S1", "day": "2027-03-01", "time": "09:00", "service": "checkup"},
    {"slot_id": "S2", "day": "2027-03-01", "time": "10:00", "service": "dental"},
    {"slot_id": "S3", "day": "2027-03-02", "time": "09:30", "service": "checkup"},
    {"slot_id": "S4", "day": "2027-03-05", "time": "14:00", "service": "checkup"},
]
BOOKINGS = {
    "B100": {"booking_id": "B100", "user_id": "u1", "slot_id": "S2"},
    "B200": {"booking_id": "B200", "user_id": "u2", "slot_id": "S3"},
}


class SearchSlotsArgs(BaseModel):
    """Find free appointment slots.

    service: "checkup" or "dental"
    from_day and to_day: dates
    limit: a whole number from 1 to 5, 3 by default
    Unknown fields are rejected, and to_day must not be before from_day.
    """

    pass


class GetBookingArgs(BaseModel):
    """Read one of the current user's bookings.

    booking_id: "B" followed by three digits. Unknown fields are rejected.
    """

    pass


def search_slots(args, user_id):
    """Return the slots that match, as a list of dictionaries, earliest first.

    Include both from_day and to_day. Return at most args.limit slots.
    """
    raise NotImplementedError


def get_booking(args, user_id):
    """Return the booking. Raise LookupError if it does not exist OR belongs to someone
    else, with the same message, so that nobody can find out which IDs are real."""
    raise NotImplementedError


TOOLS = {"search_slots": (SearchSlotsArgs, search_slots), "get_booking": (GetBookingArgs, get_booking)}


def call_tool(name, arguments, user_id):
    """Run a tool for the signed-in user. Never raise.

    Return {"ok": True, "result": ...} or {"ok": False, "error": text}.
    errors: an unknown tool (list the tools that exist), invalid arguments (use
    describe_errors), the message of a LookupError, and for any other exception only
    "internal error", so that no details leak.
    """
    raise NotImplementedError
