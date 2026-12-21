import pytest
from sklearn import metrics

from week22_classification_metrics.exercises import confusion, f1, precision, recall, roc_auc, specificity
from week22_classification_metrics.metric_report import (
    cheapest_threshold,
    evaluate_at,
    make_scores,
    render_report,
    total_cost,
)

ACTUAL = [1, 1, 1, 0, 0, 0, 0, 0]
PREDICTED = [1, 1, 0, 1, 0, 0, 0, 0]
SCORES = [0.9, 0.6, 0.3, 0.6, 0.2, 0.1, 0.3, 0.0]


def test_confusion():
    assert confusion(ACTUAL, PREDICTED) == {"tp": 2, "fp": 1, "fn": 1, "tn": 4}


def test_metrics():
    counts = {"tp": 6, "fp": 2, "fn": 6, "tn": 6}
    assert (precision(counts), recall(counts), specificity(counts)) == (0.75, 0.5, 0.75)
    assert f1(counts) == pytest.approx(0.6)


@pytest.mark.parametrize("metric", [precision, recall, specificity, f1])
def test_metrics_never_divide_by_zero(metric):
    assert metric({"tp": 0, "fp": 0, "fn": 0, "tn": 0}) == 0.0


def test_roc_auc_matches_scikit_learn():
    assert roc_auc(ACTUAL, SCORES) == pytest.approx(metrics.roc_auc_score(ACTUAL, SCORES))
    assert roc_auc([1, 0], [0.5, 0.5]) == 0.5


def test_evaluate_at():
    report = evaluate_at(ACTUAL, SCORES, 0.6)
    assert {k: report[k] for k in ("threshold", "tp", "fp", "fn", "tn")} == {
        "threshold": 0.6, "tp": 2, "fp": 1, "fn": 1, "tn": 4}
    assert report["precision"] == pytest.approx(2 / 3)
    assert evaluate_at(ACTUAL, SCORES, 1.1)["precision"] == 0.0


def test_total_cost():
    assert total_cost({"fp": 3, "fn": 2}, false_positive_cost=1, false_negative_cost=10) == 23


def test_cheapest_threshold_depends_on_cost():
    options = [0.7, 0.3, 0.6]
    assert cheapest_threshold(ACTUAL, SCORES, options, 1, 10) == 0.3
    assert cheapest_threshold(ACTUAL, SCORES, options, 10, 1) == 0.7


def test_recall_falls_as_the_threshold_rises():
    actual, scores = make_scores(0.05)
    recalls = [evaluate_at(actual, scores, t)["recall"] for t in (0.1, 0.3, 0.5, 0.7)]
    assert recalls == sorted(recalls, reverse=True) and recalls[0] > recalls[-1]


def test_render_report():
    text = render_report([evaluate_at(ACTUAL, SCORES, 0.3), evaluate_at(ACTUAL, SCORES, 0.6)])
    assert "0.3" in text and "0.67" in text
