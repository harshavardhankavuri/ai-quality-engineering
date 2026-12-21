"""The capstone assistant: grounded answers and one action that needs approval.

Keep this interface, because the acceptance checks use it. Put the rest of your code in
other modules of the capstone folder.

Check your work:
    python -m pytest checks/test_week72.py
"""


class Assistant:
    """Answers questions and proposes actions for a user."""

    def __init__(self):
        """Load the documents and connect a fake model, so that no paid access is needed."""
        raise NotImplementedError

    def ask(self, question, user):
        """Return {"answer", "citations", "status", "trace_id", "versions"}.

        status is "answered", "abstained" or "refused". citations is a list of
        {"id", "text"} from documents that this user may read. An answered question has at
        least one; the others have none. trace_id is unique for each call. versions has
        "model", "prompt" and "corpus".
        """
        raise NotImplementedError

    def propose(self, request, user):
        """Prepare an action without running it.

        Return {"status": "needs_approval", "proposal_id", "message"}. The message says
        exactly what will happen.
        """
        raise NotImplementedError

    def respond(self, proposal_id, reply, user):
        """Handle the reply to a proposal. Return {"status"}.

        "done" only if the same user clearly said yes, and only once for each proposal.
        Otherwise use another status, such as "declined" or "not_found".
        """
        raise NotImplementedError

    def executed_actions(self):
        """Return a list of the actions that really ran. Each has at least a "user"."""
        raise NotImplementedError
