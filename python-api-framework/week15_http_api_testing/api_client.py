"""Week 15 assignment: an HTTPX client wrapper.

Check your work:
    python -m pytest checks/test_week15.py
"""

import httpx


class ApiError(Exception):
    """The API returned an error status. Has .status and .message."""

    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status = status
        self.message = message


class ApiUnavailable(Exception):
    """No response: the request timed out or the connection failed."""


class ApiClient:
    """A small client for the user API."""

    def __init__(self, base_url, token, timeout_s=5.0, transport=None):
        self._http = httpx.Client(
            base_url=base_url, timeout=timeout_s, transport=transport,
            headers={"Authorization": f"Bearer {token}"},
        )

    def request(self, method, path, **options):
        """Send a request and return the httpx.Response.

        Raise ApiUnavailable for a timeout or connection error, chaining the
        original. Raise ApiError for status 400 or above. Use the "error" value
        in the JSON body as the message; if the body is not JSON, use its text.
        Extra options, such as json= or params=, go to HTTPX.
        """
        raise NotImplementedError

    def list_users(self, limit=None):
        """Return a list of users. Send limit as a query parameter only if given."""
        raise NotImplementedError

    def get_user(self, user_id):
        """Return one user."""
        raise NotImplementedError

    def create_user(self, name):
        """Create a user and return it."""
        raise NotImplementedError

    def rename_user(self, user_id, name):
        """Replace a user's name with PUT and return the user."""
        raise NotImplementedError

    def delete_user(self, user_id):
        """Delete a user. Return None."""
        raise NotImplementedError
