"""Week 25 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week25.py
"""


def make_batches(rows, size):
    """Split rows into lists of at most `size`, in order. The last may be shorter."""
    raise NotImplementedError


def early_stop_epoch(losses, patience):
    """Return the index of the epoch to keep.

    Read validation losses in order and track the best. Stop once `patience`
    epochs in a row have failed to beat it, and return the index of the best so
    far. Later epochs must not affect the answer.
    """
    raise NotImplementedError


def diagnose(train_score, validation_score, target=0.8, max_gap=0.1):
    """Return "underfitting", "overfitting" or "good fit".

    Underfitting: the training score is below the target.
    Overfitting: the training score meets the target, but is more than max_gap
    above the validation score.
    """
    raise NotImplementedError
