import numpy as np
import pytest

from week24_neural_networks import tiny_network as net
from week24_neural_networks.exercises import descend, neuron, numeric_gradient, sigmoid


def test_sigmoid():
    assert sigmoid(0) == 0.5
    assert sigmoid(2) == pytest.approx(0.8808, abs=1e-4)


def test_neuron():
    assert neuron([1, 2], [3, -1], -1) == 0.5
    assert neuron([1, 0], [2, 9], 0) == pytest.approx(0.8808, abs=1e-4)


def test_numeric_gradient():
    assert numeric_gradient(lambda w: (w - 3) ** 2, 1.0) == pytest.approx(-4.0)


def test_descend():
    def loss(w):
        return (w - 3) ** 2

    assert descend(loss, 0.0, 0.1, 100) == pytest.approx(3.0, abs=1e-3)
    assert abs(descend(loss, 0.0, 1.5, 10) - 3) > 100


def test_forward_shapes_and_values():
    weights = {"w1": np.zeros((2, 3)), "b1": np.zeros(3), "w2": np.zeros((3, 1)), "b2": np.zeros(1)}
    hidden, output = net.forward(net.INPUTS, weights)
    assert hidden.shape == (4, 3) and output.shape == (4, 1)
    assert np.allclose(output, 0.5)


def test_forward_matches_the_gradients():
    weights = net.make_weights(3, seed=1)
    gradient = net.backward(net.INPUTS, net.TARGETS, weights)["w1"][0, 0]

    def loss(value):
        changed = {**weights, "w1": weights["w1"].copy()}
        changed["w1"][0, 0] = value
        return net.mean_squared_error(net.forward(net.INPUTS, changed)[1], net.TARGETS)

    start = weights["w1"][0, 0]
    assert gradient == pytest.approx((loss(start + 1e-5) - loss(start - 1e-5)) / 2e-5, abs=1e-6)


def test_network_learns_xor():
    weights, losses = net.train()
    assert len(losses) == 3000 and losses[-1] < 0.01 < losses[0]
    assert net.forward(net.INPUTS, weights)[1].round().ravel().tolist() == [0, 1, 1, 0]


def test_one_hidden_unit_is_not_enough():
    assert net.train(hidden=1)[1][-1] > 0.1


def test_training_is_repeatable():
    assert net.train(epochs=20, seed=3)[1] == net.train(epochs=20, seed=3)[1]
