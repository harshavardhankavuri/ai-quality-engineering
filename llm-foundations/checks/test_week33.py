import pytest

from week33_sampling.exercises import apply_stop, apply_temperature, top_p_filter
from week33_sampling.sampling_experiment import (
    compare_settings,
    make_simulated_model,
    run_repeatedly,
)

SCORES = {"yes": 2.0, "no": 1.0, "maybe": 0.0}


def test_temperature_one_is_plain_softmax():
    result = apply_temperature(SCORES, 1)
    assert result["yes"] == pytest.approx(0.6652, abs=1e-4)
    assert sum(result.values()) == pytest.approx(1)


def test_temperature_changes_the_spread():
    cold, warm = apply_temperature(SCORES, 0.1), apply_temperature(SCORES, 10)
    assert cold["yes"] > 0.99 and 0.33 < warm["yes"] < 0.4


def test_temperature_limits():
    assert apply_temperature(SCORES, 0) == {"yes": 1.0, "no": 0.0, "maybe": 0.0}
    assert apply_temperature({"b": 1, "a": 1}, 0) == {"b": 0.0, "a": 1.0}
    with pytest.raises(ValueError):
        apply_temperature(SCORES, -1)


def test_top_p_filter():
    probabilities = {"c": 0.2, "a": 0.5, "b": 0.3}
    assert top_p_filter(probabilities, 0.5) == {"a": 1.0}
    assert top_p_filter(probabilities, 0.6) == pytest.approx({"a": 0.625, "b": 0.375})
    assert top_p_filter(probabilities, 1.0) == pytest.approx(probabilities)


def test_apply_stop():
    assert apply_stop("one\nEND two ###", ["###", "END"]) == "one\n"
    assert apply_stop("one", ["END"]) == "one"


def scripted(*outputs):
    remaining = iter(outputs)

    def model(prompt):
        output = next(remaining)
        if isinstance(output, Exception):
            raise output
        return output

    return model


def test_run_repeatedly():
    model = scripted("A", "B", "A", TimeoutError(), "A")
    assert run_repeatedly(model, "q", 5, lambda text: text == "A") == {
        "runs": 5, "distinct": 2, "top_share": 0.6, "success_rate": 0.6, "errors": 1}


def test_run_repeatedly_when_everything_fails():
    summary = run_repeatedly(scripted(TimeoutError(), TimeoutError()), "q", 2, bool)
    assert summary == {"runs": 2, "distinct": 0, "top_share": 0.0, "success_rate": 0.0, "errors": 2}


def test_higher_temperature_varies_more():
    results = compare_settings(lambda t: make_simulated_model(t, seed=1), [0, 1.5], "q", 200,
                               lambda text: "Paris" in text)
    assert results[0]["distinct"] == 1 and results[0]["success_rate"] == 1.0
    assert results[1.5]["distinct"] == 4 and results[1.5]["success_rate"] < 1.0
