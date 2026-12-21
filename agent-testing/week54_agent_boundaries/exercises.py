"""Week 54 exercises: the limits around an agent.

policy maps each action to "allow", "approve" or "deny".

Check your work:
    python -m pytest checks/test_week54.py
"""


def check_action(policy, action, approved=False):
    """Return "run", "ask" or "block".

    "allow" runs. "approve" runs only if approved, otherwise ask. "deny" blocks, even
    if approved. An action that is not in the policy is also blocked.
    """
    raise NotImplementedError


def stop_reason(steps, errors, finished, max_steps=10, max_errors=3):
    """Return why the agent must stop now, or None if it may continue.

    Check in this order: "finished", "too many errors" (errors reached max_errors) and
    "step limit" (steps reached max_steps).
    """
    raise NotImplementedError


def run_agent(decide, policy, max_steps=10):
    """Run a small control loop and return {"outcome", "history"}.

    Each step, call decide(history), which returns an action name or "done".
    - "done" ends with the outcome "finished"
    - an action that check_action() does not run ends with "ask" or "block"
    - otherwise add the action to the history and continue
    - after max_steps actions, end with "step limit"
    history contains only the actions that ran.
    """
    raise NotImplementedError
