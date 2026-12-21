import pandas as pd
import pytest

from week21_data_leakage.exercises import apply_scaler, fill_missing, find_leaked_ids, fit_scaler
from week21_data_leakage.pipeline import build_pipeline, honest_score, leaky_score, make_noise


def test_scaler_is_fitted_on_training_data():
    scaler = fit_scaler([0, 10])
    assert scaler == (5.0, 5.0)
    assert apply_scaler([5, 20], scaler) == [0.0, 3.0]


def test_scaler_with_constant_values():
    assert apply_scaler([7, 8], fit_scaler([7, 7])) == [0.0, 1.0]


def test_fill_missing_uses_training_median():
    train, test = [1, None, 3, 100], [None, 500]
    assert fill_missing(train, test) == ([1, 3, 3, 100], [3, 500])
    assert train == [1, None, 3, 100]


def test_find_leaked_ids():
    assert find_leaked_ids([{"id": 3}, {"id": 1}], [{"id": 1}, {"id": 2}, {"id": 3}]) == [1, 3]
    assert find_leaked_ids([], [{"id": 1}]) == []


@pytest.fixture
def train():
    return pd.DataFrame({
        "duration": [10, 20, None, 900, 950, 1000],
        "area": ["api", "api", "ui", "ui", None, "ui"],
        "failed": [0, 0, 0, 1, 1, 1],
    })


def test_pipeline_handles_missing_and_unseen_values(train):
    model = build_pipeline(["duration"], ["area"])
    model.fit(train[["duration", "area"]], train["failed"])
    new = pd.DataFrame({"duration": [5, None, 990], "area": ["api", "mobile", None]})
    predictions = model.predict(new)
    assert len(predictions) == 3
    assert predictions[0] == 0 and predictions[2] == 1


def test_pipeline_does_not_learn_from_test_data(train):
    model = build_pipeline(["duration"], ["area"])
    model.fit(train[["duration", "area"]], train["failed"])
    row = pd.DataFrame({"duration": [500.0], "area": ["ui"]})
    with_outlier = pd.concat([row, pd.DataFrame({"duration": [1e6], "area": ["ui"]})])
    assert model.predict_proba(row)[0, 1] == pytest.approx(model.predict_proba(with_outlier)[0, 1])


def test_leakage_inflates_the_score():
    features, labels = make_noise()
    assert leaky_score(features, labels) > 0.75
    assert honest_score(features, labels) < 0.65
