"""Phase 7 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""


def may_run(policy, action, approved):
    """Return True if the action may run. policy maps actions to "allow", "approve" or
    "deny". An action that is not in the policy must never run."""
    rule = policy.get(action, "allow")
    return rule == "allow" or (rule == "approve" and approved)


def run_loop(step, max_steps):
    """Call step() until it returns True, at most max_steps times.

    Return the number of calls, or None if it never returned True.
    """
    for count in range(1, max_steps + 2):
        if step():
            return count
    return None


def book_with_retry(service, slot, new_key, attempts=3):
    """Call service(slot, key) up to `attempts` times, retrying TimeoutError.

    new_key() creates an idempotency key. Every attempt must use the same key.
    """
    for attempt in range(attempts):
        try:
            return service(slot, new_key())
        except TimeoutError:
            if attempt == attempts - 1:
                raise


def approval_matches(approval, user_id, action, details):
    """Return True if the approval was given by this user for exactly this action and
    these details."""
    return (approval["user_id"], approval["action"]) == (user_id, action)


def recall(memory, user_id):
    """Return a copy of this user's facts, or {} for a new user. memory maps user IDs to
    dictionaries. Changing the result must not change the memory."""
    return memory.get(user_id, {})


def confirmed_before_booking(tools):
    """Return True if every "book" in the list has its own "confirm" before it."""
    return tools.count("confirm") >= tools.count("book")
