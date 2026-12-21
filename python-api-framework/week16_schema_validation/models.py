"""Week 16 assignment: typed models for a user API.

Replace each `pass` with fields and settings that follow the docstring.

Check your work:
    python -m pytest checks/test_week16.py
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Address(BaseModel):
    """city: 1 to 50 characters. postcode: text, optional, None by default."""

    pass


class CreateUserRequest(BaseModel):
    """What a client sends.

    name: 1 to 100 characters, after trimming spaces
    age: a whole number from 18 to 120. The text "30" is NOT accepted
    role: "viewer" or "admin", "viewer" by default
    address: an Address, required
    Unknown fields are rejected.
    """

    pass


class UserResponse(BaseModel):
    """What the API returns.

    id: a whole number greater than 0
    name: text
    address: an Address
    Unknown fields are ignored, so a new server field does not break clients.
    """

    pass


def to_payload(model):
    """Return a JSON-ready dictionary without any None values."""
    raise NotImplementedError
