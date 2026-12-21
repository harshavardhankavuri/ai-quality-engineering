"""Week 68 exercises.

A span is {"trace_id", "span_id", "parent_id", "name", "start_ms", "end_ms"}. The first
span of a trace has a parent_id of None.

Check your work:
    python -m pytest checks/test_week68.py
"""


def span_tree(spans):
    """Return the spans of one trace as indented lines, in start order.

    Each line is two spaces per level, the name, and the duration, such as
    "  retrieval 120 ms". Children follow their parent.
    """
    raise NotImplementedError


def find_orphans(spans):
    """Return the sorted span_ids whose parent is missing from the same trace.

    An orphan means that the trace ID or the parent was lost between two services.
    """
    raise NotImplementedError


def cost_by(calls, dimension, prices):
    """Return {value of the dimension: total cost rounded to 6 decimals}.

    Each call is {"model", "input_tokens", "output_tokens", ...}. prices maps a model to
    (input price, output price) per million tokens. An unknown model raises KeyError,
    rather than counting as free.
    """
    raise NotImplementedError
