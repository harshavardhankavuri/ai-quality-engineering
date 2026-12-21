"""Week 24 assignment: a two-layer network in NumPy that learns XOR.

Run it from the ml-quality-harness folder:
    python week24_neural_networks/tiny_network.py

Shapes: inputs (4, 2), w1 (2, hidden), b1 (hidden,), w2 (hidden, 1), b2 (1,).

Check your work:
    python -m pytest checks/test_week24.py
"""

import numpy as np

INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
TARGETS = np.array([[0], [1], [1], [0]], dtype=float)


def make_weights(hidden, seed):
    """Return small random starting weights."""
    generator = np.random.default_rng(seed)
    return {"w1": generator.normal(size=(2, hidden)), "b1": np.zeros(hidden),
            "w2": generator.normal(size=(hidden, 1)), "b2": np.zeros(1)}


def forward(inputs, weights):
    """Return (hidden activations, output).

    hidden = tanh(inputs @ w1 + b1)
    output = sigmoid(hidden @ w2 + b2)
    """
    raise NotImplementedError


def mean_squared_error(output, targets):
    """Return the mean of the squared differences as a float."""
    raise NotImplementedError


def backward(inputs, targets, weights):
    """Return the gradient of the loss for every weight. Provided: read it, then use it."""
    hidden, output = forward(inputs, weights)
    output_error = 2 * (output - targets) / len(inputs) * output * (1 - output)
    hidden_error = output_error @ weights["w2"].T * (1 - hidden ** 2)
    return {"w1": inputs.T @ hidden_error, "b1": hidden_error.sum(axis=0),
            "w2": hidden.T @ output_error, "b2": output_error.sum(axis=0)}


def train(hidden=4, learning_rate=1.0, epochs=3000, seed=1):
    """Train on XOR and return (weights, losses).

    Each epoch: record the current loss, get the gradients from backward(), then
    subtract learning_rate * gradient from every weight. losses has one float per
    epoch.
    """
    raise NotImplementedError


def main():
    for hidden, rate in ((1, 1.0), (4, 1.0), (4, 0.01)):
        weights, losses = train(hidden, rate)
        print(f"hidden={hidden} rate={rate} loss={losses[-1]:.4f}",
              forward(INPUTS, weights)[1].round(2).ravel())


if __name__ == "__main__":
    main()
