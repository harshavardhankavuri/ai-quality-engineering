"""Week 57 assignment: trace capture and trajectory evaluation.

Check your work:
    python -m pytest checks/test_week57.py
"""


try:
    from week57_agent_traces.exercises import in_order, tools_used
except ModuleNotFoundError:  # when this file is run directly
    from exercises import in_order, tools_used

SECRET_FIELDS = ("password", "token", "phone", "email")


def redact(value):
    """Return a copy with the value of every key in SECRET_FIELDS replaced by "***".

    Look inside nested dictionaries and lists, and ignore the case of keys.
    """
    raise NotImplementedError


class Recorder:
    """Records the events of one task."""

    def __init__(self, trace_id):
        self.trace_id = trace_id
        self.events = []

    def record(self, kind, **data):
        """Append {"trace_id", "step", "type": kind, ...data}, with data redacted.

        step counts from 1. Later changes to the caller's data must not change the event.
        """
        raise NotImplementedError

    def call(self, name, function, **arguments):
        """Call a tool and record it.

        Record "tool_call" with tool and arguments, then "tool_result" with tool, ok
        and either result or error (the exception type only). Return the result, or let
        the exception through after recording it.
        """
        raise NotImplementedError


def evaluate(trace, expectation):
    """Return a sorted list of problems with a trace. An empty list means it is good.

    expectation may have these keys; skip the ones that are absent:
      "required_order": tools that must appear in this order -> "wrong order"
      "forbidden": tools that must not be used -> "forbidden tool: NAME"
      "max_calls": the most tool calls allowed -> "too many calls"
      "final_contains": text in the final event, ignoring case -> "wrong final answer"
    Always check:
      no "final" event -> "no final answer"
      the last result of some tool is not ok and the final text has the word
      "booked" -> "claims success after a failure"
    """
    raise NotImplementedError
