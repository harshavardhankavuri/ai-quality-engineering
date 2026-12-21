"""Week 23 assignment: regression evaluation with segment analysis.

Run it from the ml-quality-harness folder:
    python week23_regression/regression_report.py

Check your work:
    python -m pytest checks/test_week23.py
"""

import numpy as np
import pandas as pd


def make_suites(rows=600, seed=0):
    """Return synthetic test suites: tests, workers, area and minutes."""
    generator = np.random.default_rng(seed)
    data = pd.DataFrame({
        "tests": generator.integers(10, 500, rows),
        "workers": generator.integers(1, 9, rows),
        "area": generator.choice(["api", "ui", "mobile"], rows, p=[0.6, 0.3, 0.1]),
    })
    noise = np.where(data["area"] == "mobile", 25, 3)
    data["minutes"] = 5 + data["tests"] * 0.1 - data["workers"] * 2 + generator.normal(0, 1, rows) * noise
    return data


def train_and_predict(data, seed=0):
    """Train on "tests" and "workers" to predict "minutes".

    Hold out 25% of the rows. Return only the test rows, as a copy of the data
    with two new columns: "predicted" (linear regression) and "baseline" (the mean
    of the training minutes).
    """
    raise NotImplementedError


def score(results, column):
    """Return {"mae", "rmse", "r2"} comparing results[column] with results["minutes"]."""
    raise NotImplementedError


def errors_by_segment(results, segment):
    """Return a list of {"segment", "rows", "mae"}, worst first.

    segment is a column name, such as "area". Use the "predicted" column.
    """
    raise NotImplementedError


def main():
    results = train_and_predict(make_suites())
    for column in ("baseline", "predicted"):
        print(column, score(results, column))
    for row in errors_by_segment(results, "area"):
        print(row)


if __name__ == "__main__":
    main()
