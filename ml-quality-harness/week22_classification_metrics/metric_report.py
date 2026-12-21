"""Week 22 assignment: metric report and threshold choice.

Run it from the ml-quality-harness folder:
    python week22_classification_metrics/metric_report.py

Check your work:
    python -m pytest checks/test_week22.py
"""

from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split


def evaluate_at(actual, scores, threshold):
    """Return threshold, tp, fp, fn, tn, precision, recall and f1 in a dictionary.

    A score equal to the threshold counts as positive. Undefined metrics are 0.0.
    You may use scikit-learn or your own exercises.
    """
    raise NotImplementedError


def total_cost(report, false_positive_cost, false_negative_cost):
    """Return the business cost of the mistakes in an evaluate_at() report."""
    raise NotImplementedError


def cheapest_threshold(actual, scores, thresholds, false_positive_cost, false_negative_cost):
    """Return the threshold with the lowest total cost, and the lowest one if tied."""
    raise NotImplementedError


def render_report(reports):
    """Return a text table with one row per threshold and metrics to 2 decimal places."""
    raise NotImplementedError


def make_scores(positive_share, seed=0):
    """Train on synthetic data and return (actual labels, scores) for the test set."""
    x, y = make_classification(n_samples=2000, weights=[1 - positive_share], flip_y=0.05,
                               class_sep=0.8, random_state=seed)
    x_train, x_test, y_train, y_test = train_test_split(x, y, stratify=y, random_state=seed)
    model = LogisticRegression(max_iter=1000).fit(x_train, y_train)
    return y_test.tolist(), model.predict_proba(x_test)[:, 1].tolist()


def main():
    for name, share in (("Balanced", 0.5), ("Imbalanced", 0.05)):
        actual, scores = make_scores(share)
        print(name)
        print(render_report([evaluate_at(actual, scores, t) for t in (0.3, 0.5, 0.7)]))


if __name__ == "__main__":
    main()
