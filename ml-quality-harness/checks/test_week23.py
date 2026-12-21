import pytest

from week23_regression.exercises import describe_bias, mae, r_squared, rmse
from week23_regression.regression_report import errors_by_segment, make_suites, score, train_and_predict


def test_metrics():
    assert mae([1, 2, 3, 10], [2, 1, 4, 1]) == 3.0
    assert rmse([0, 0], [3, 4]) == pytest.approx(3.5355, abs=1e-4)
    assert r_squared([1, 2, 3], [1, 2, 3]) == 1.0
    assert r_squared([1, 2, 3], [2, 2, 2]) == 0.0


@pytest.mark.parametrize("predicted, expected", [
    ([8, 8], "too low"), ([12, 12], "too high"), ([11, 9], "balanced"), ([9.5, 9.5], "balanced"),
])
def test_describe_bias(predicted, expected):
    assert describe_bias([10, 10], predicted) == expected


@pytest.fixture(scope="module")
def results():
    return train_and_predict(make_suites())


def test_only_held_out_rows_are_returned(results):
    data = make_suites()
    assert len(results) == 150
    assert "predicted" not in data
    assert results["baseline"].nunique() == 1
    train_mean = data.drop(results.index)["minutes"].mean()
    assert results["baseline"].iloc[0] == pytest.approx(train_mean)


def test_model_beats_baseline(results):
    model, baseline = score(results, "predicted"), score(results, "baseline")
    assert model["mae"] < baseline["mae"] and model["rmse"] < baseline["rmse"]
    assert baseline["r2"] < 0.05 < model["r2"]
    assert model["rmse"] >= model["mae"]


def test_worst_segment_comes_first(results):
    segments = errors_by_segment(results, "area")
    assert segments[0]["segment"] == "mobile"
    assert segments[0]["mae"] > 3 * segments[-1]["mae"]
    assert sum(row["rows"] for row in segments) == len(results)
