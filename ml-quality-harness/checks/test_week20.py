import pytest
from sklearn.datasets import load_iris

from week20_supervised_unsupervised.exercises import assign_clusters, majority_label, nearest_neighbour, split_rows
from week20_supervised_unsupervised.first_models import cluster, describe, evaluate_classifier


def test_split_rows():
    rows = list(range(10))
    train, test = split_rows(rows, 0.3, seed=1)
    assert len(test) == 3 and sorted(train + test) == rows
    assert rows == list(range(10))
    assert split_rows(rows, 0.3, seed=1) == (train, test)
    assert any(split_rows(rows, 0.3, seed=s) != (train, test) for s in (2, 3, 4))


def test_majority_label():
    assert majority_label(["b", "a", "b"]) == "b"
    assert majority_label(["b", "a"]) == "a"


def test_nearest_neighbour():
    train = [((0, 0), "low"), ((10, 10), "high")]
    assert nearest_neighbour(train, (2, 1)) == "low"
    assert nearest_neighbour(train, (9, 4)) == "high"


def test_assign_clusters():
    assert assign_clusters([1, 9, 4, 6], [0, 10]) == [0, 1, 0, 1]


@pytest.fixture(scope="module")
def iris():
    return load_iris()


def test_describe(iris):
    summary = describe(iris)
    assert summary["rows"] == 150 and len(summary["features"]) == 4
    assert summary["class_counts"] == {"setosa": 50, "versicolor": 50, "virginica": 50}


def test_classifier_beats_baseline(iris):
    scores = evaluate_classifier(iris.data, iris.target)
    assert scores["test_rows"] == 45
    assert scores["baseline"] == pytest.approx(1 / 3)
    assert scores["model"] > 0.85
    assert scores == evaluate_classifier(iris.data, iris.target)


def test_cluster_groups_similar_rows():
    groups = cluster([[0, 0], [0, 1], [9, 9], [9, 8]], 2)
    assert groups[0] == groups[1] != groups[2] == groups[3]
