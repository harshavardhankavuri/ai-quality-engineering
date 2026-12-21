"""Phase 3 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""


def recall(tp, fp, fn):
    """Return the share of actual positives that were found, or 0.0 if there were none."""
    return tp / (tp + fp) if tp + fp else 0.0


def scale(train, test):
    """Scale both lists to 0 to 1, using the minimum and maximum of the training data."""
    low, high = min(train + test), max(train + test)
    return [(v - low) / (high - low) for v in train], [(v - low) / (high - low) for v in test]


def rmse(actual, predicted):
    """Return the root mean squared error."""
    squared = [(a - p) ** 2 for a, p in zip(actual, predicted)]
    return sum(squared) ** 0.5 / len(squared)


def apply_threshold(scores, threshold):
    """Return 1 for each score at or above the threshold, otherwise 0."""
    return [int(score > threshold) for score in scores]


def beats_baseline(model_errors, baseline_errors):
    """Return True if the model's mean error is lower than the baseline's."""
    return sum(model_errors) / len(model_errors) > sum(baseline_errors) / len(baseline_errors)


def split(rows, test_rows):
    """Return (train, test), where test is the last test_rows rows. Never overlap."""
    return rows[:-test_rows + 1], rows[-test_rows:]
