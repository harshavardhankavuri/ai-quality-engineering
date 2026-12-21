"""Week 66 assignment: summarise a load test.

Each sample is {"at": seconds from the start, "latency_ms", "ok": bool,
"stages": {stage: milliseconds}}.

Check your work:
    python -m pytest checks/test_week66.py
"""

try:
    from week66_load_testing.exercises import percentile
except ModuleNotFoundError:  # when this file is run directly
    from exercises import percentile


def summarise(samples, duration_s):
    """Return {"requests", "throughput", "error_rate", "p50", "p95", "p99"}.

    throughput is SUCCESSFUL requests per second. The percentiles use successful requests
    only, because a fast error must not make the service look quick. They are None if no
    request succeeded. Raise ValueError if there are no samples.
    """
    raise NotImplementedError


def stage_breakdown(samples):
    """Return {stage: p95 of that stage} for successful requests."""
    raise NotImplementedError


def drop_warm_up(samples, warm_up_s):
    """Return the samples that started at or after warm_up_s. Cold caches distort a baseline."""
    raise NotImplementedError


def compare_with_baseline(baseline, current, tolerance=0.1):
    """Compare two summaries and return the sorted names of the measures that got worse.

    p50, p95 and p99: worse if higher than the baseline by more than the tolerance, as a
    share. throughput: worse if lower by more than the tolerance. error_rate: worse if
    it rose by more than 0.01. A measure that is None now, but was not before, is worse.
    """
    raise NotImplementedError
