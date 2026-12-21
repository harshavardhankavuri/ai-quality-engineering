"""Week 20 assignment: a classifier, a baseline and a clustering model.

Run it from the ml-quality-harness folder:
    python week20_supervised_unsupervised/first_models.py

Check your work:
    python -m pytest checks/test_week20.py
"""

from sklearn.datasets import load_iris


def describe(dataset):
    """Return {"rows", "features", "classes", "class_counts"} for a scikit-learn dataset.

    features and classes are lists of names. class_counts maps a class name to its
    number of rows, as a plain int.
    """
    raise NotImplementedError


def evaluate_classifier(features, labels, seed=42):
    """Return {"baseline", "model", "test_rows"}, with accuracy measured on the test set.

    Hold out 30% of the rows and keep the class proportions (stratify). The
    baseline predicts the most frequent class. The same seed gives the same result.
    """
    raise NotImplementedError


def cluster(features, groups, seed=42):
    """Group rows without using labels. Return one cluster number per row, as a list."""
    raise NotImplementedError


def main():
    iris = load_iris()
    print(describe(iris))
    print(evaluate_classifier(iris.data, iris.target))
    print(cluster(iris.data, 3))


if __name__ == "__main__":
    main()
