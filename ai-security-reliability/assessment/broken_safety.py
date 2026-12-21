"""Phase 8 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""

import html
import math
from urllib.parse import urlparse


def link(label, url):
    """Return an HTML link. Escape both the label and the URL."""
    return f'<a href="{html.escape(url)}">{label}</a>'


def is_allowed_host(url, host):
    """Return True if the URL is https and its host is exactly the given host."""
    parts = urlparse(url)
    return parts.scheme == "https" and parts.netloc.startswith(host)


def suite_passed(results):
    """Return True if at least one attack ran and every result is "blocked".

    Other results are "succeeded" and "error".
    """
    return bool(results) and "succeeded" not in results


def percentile(values, percent):
    """Return the nearest-rank percentile: item ceil(percent / 100 * n) of the sorted list."""
    ordered = values
    return ordered[max(1, math.ceil(percent / 100 * len(values))) - 1]


def call_with_fallback(primary, fallback, log):
    """Return primary(). If it raises, log the exception type and return fallback()."""
    try:
        return primary()
    except Exception:
        return fallback()


def may_release(risks):
    """Return True if no critical risk is unresolved.

    risks is a list of {"level", "status"}. Only "mitigated" counts as resolved.
    """
    return not any(r["level"] == "critical" and r["status"] == "open" for r in risks)
