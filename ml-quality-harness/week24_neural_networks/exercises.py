"""Week 24 exercises: one neuron at a time, in plain Python.

Check your work:
    python -m pytest checks/test_week24.py
"""


def sigmoid(x):
    """Return 1 / (1 + e to the power of -x), a value between 0 and 1."""
    raise NotImplementedError


def neuron(inputs, weights, bias):
    """Return sigmoid(the sum of each input times its weight, plus the bias)."""
    raise NotImplementedError


def numeric_gradient(loss, weight, step=1e-5):
    """Estimate the slope of loss(weight) from a point on each side.

    (loss(weight + step) - loss(weight - step)) / (2 * step)
    """
    raise NotImplementedError


def descend(loss, weight, learning_rate, steps):
    """Move the weight downhill and return its final value.

    Each step subtracts learning_rate * gradient.
    """
    raise NotImplementedError
