"""Phase 3 assessment, part C: build something new.

A model can look good overall and still fail one group of users. Build an audit
that finds those groups. Use plain Python.

Each row is {"segment": "mobile", "actual": 1, "predicted": 0}.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""

VALUES = (0, 1)


def validate_rows(rows):
    """Return a list of problems, each naming the row's position (from 1) and field.

    segment must be text that is not empty. actual and predicted must be 0 or 1.
    Report every problem.
    """
    raise NotImplementedError


def audit(rows, min_rows=5, max_gap=0.1):
    """Compare recall in each segment with the overall recall.

    Return {"overall_recall": ..., "segments": [...]}. Each segment is
    {"segment", "positives", "recall", "status"}, sorted by name.

    Recall is found positives / actual positives, or None with no positives.
    status is:
      "too little data"  fewer than min_rows actual positives
      "review"           recall is more than max_gap below the overall recall
      "ok"               anything else
    Invalid rows raise ValueError.
    """
    raise NotImplementedError


def render_audit(result):
    """Return a text report with one line per segment: name, recall and status.

    Show a recall of None as "n/a".
    """
    raise NotImplementedError
