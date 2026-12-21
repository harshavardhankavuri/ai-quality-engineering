"""Week 17 assignment: reproducible synthetic test data in SQLite.

Check your work:
    python -m pytest checks/test_week17.py
"""

import sqlite3

AREAS = ("login", "search", "checkout")


def create_schema(db):
    """Create a "users" table if it does not exist.

    id: INTEGER PRIMARY KEY
    email: TEXT, required and unique
    area: TEXT, required
    Running this twice must not fail.
    """
    raise NotImplementedError


def make_users(count, seed=0):
    """Return a list of count dictionaries with "id", "email" and "area".

    IDs start at 1. Every email is unique and ends with "@example.test", a name
    reserved for testing. Choose the area at random from AREAS, using the seed so
    the same arguments always give the same users.
    """
    raise NotImplementedError


def reset_users(db, users):
    """Replace every row in the table with these users, in one transaction.

    If any insert fails, the previous rows must still be there.
    Hint: use the connection as a context manager.
    """
    raise NotImplementedError


def find_user(db, email):
    """Return a user as a dictionary, or None if there is no such email."""
    raise NotImplementedError


def main():
    with sqlite3.connect(":memory:") as db:
        create_schema(db)
        reset_users(db, make_users(5))
        print(find_user(db, make_users(5)[0]["email"]))


if __name__ == "__main__":
    main()
