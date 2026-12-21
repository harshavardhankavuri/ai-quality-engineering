"""Week 68 assignment: a small tracer and dashboard metrics.

Check your work:
    python -m pytest checks/test_week68.py
"""

import itertools
import math
import time
from contextlib import contextmanager

ALLOWED_ATTRIBUTES = {"model", "prompt_version", "corpus_version", "input_tokens", "output_tokens",
                      "cost", "status", "chunks"}


class Tracer:
    """Records spans. clock returns the time in milliseconds."""

    def __init__(self, trace_id, clock=lambda: time.perf_counter() * 1000):
        self.trace_id = trace_id
        self.spans = []
        self._clock = clock
        self._ids = itertools.count(1)
        self._stack = []

    @contextmanager
    def span(self, name, **attributes):
        """Record a span around a block of code:

            with tracer.span("generation", model="m1") as span:
                span["attributes"]["output_tokens"] = 12

        The span is {"trace_id", "span_id", "parent_id", "name", "start_ms", "end_ms",
        "attributes", "error"}. Number the span_ids from 1. The parent is the span that
        is open now, or None. error is None or the exception type. An exception must
        still end the span, and then continue to the caller. Add spans to self.spans
        when they START.

        When the span ends, drop every attribute that is not in ALLOWED_ATTRIBUTES, so
        that prompts and personal data cannot enter the trace by accident.
        """
        raise NotImplementedError


def dashboard(traces):
    """Return dashboard numbers for a list of traces. Each trace is a list of spans.

    {"requests": number of traces,
     "error_rate": share of traces with an error in any span,
     "p95_latency_ms": nearest-rank 95th percentile of the first span of each trace,
     "total_tokens": the sum of input_tokens and output_tokens,
     "cost_per_request": total cost / requests}
    Missing attributes count as 0. With no traces, the latency is None and the rest are 0.
    """
    raise NotImplementedError


def find_alerts(metrics, limits):
    """Return the sorted names of the metrics above their limit. Skip a value of None.

    A limit for a metric that does not exist raises KeyError: an alert that can never
    fire is worse than none.
    """
    raise NotImplementedError
