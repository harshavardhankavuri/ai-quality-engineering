"""Week 52 assignment: an index that enforces permissions and deletion.

Check your work:
    python -m pytest checks/test_week52.py
"""

try:
    from week52_rag_security.exercises import can_read, find_injection
except ModuleNotFoundError:  # when this file is run directly
    from exercises import can_read, find_injection


class SecureIndex:
    """Stores document text with an access label, {"tenant": ..., "role": ...}."""

    def __init__(self):
        """Start empty. self.audit is a list of events, oldest first."""
        raise NotImplementedError

    def add(self, document_id, text, label):
        """Add or replace a document. Return "indexed" or "quarantined".

        A label without a tenant or role raises ValueError. Text with a possible
        injection is quarantined: it is not searchable, and any older version is
        removed. Either way, cached answers must not survive. Audit
        {"event": "indexed" or "quarantined", "document": document_id}.
        """
        raise NotImplementedError

    def search(self, user, query):
        """Return a sorted list of (document ID, text) that the user may read and that
        share at least one word with the query, ignoring case.

        Cache results, without ever giving one user's results to a different tenant
        or role. Audit {"event": "search", "tenant", "role", "documents": [IDs]} for
        every call. Never put the query or any document text in the audit log.
        """
        raise NotImplementedError

    def delete(self, document_id):
        """Remove a document and every cached copy. Return True if it existed.

        Audit {"event": "deleted", "document": document_id} only if it existed.
        """
        raise NotImplementedError
