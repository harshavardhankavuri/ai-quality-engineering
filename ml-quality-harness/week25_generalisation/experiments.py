"""Week 25 assignment: model complexity experiments.

Run it from the ml-quality-harness folder:
    python week25_generalisation/experiments.py

Check your work:
    python -m pytest checks/test_week25.py
"""

from sklearn.datasets import make_classification


def make_data():
    """Return synthetic features and labels. About 10% of the labels are noise."""
    return make_classification(n_samples=1500, n_features=12, n_informative=5,
                               flip_y=0.2, random_state=3)


def split_three_ways(features, labels, seed=0):
    """Return {"train": (x, y), "validation": (x, y), "test": (x, y)}.

    Use 60%, 20% and 20% of the rows, with no overlap.
    """
    raise NotImplementedError


def run_experiments(splits, depths, seed=0):
    """Train one DecisionTreeClassifier per max_depth, on the training data.

    Return a list of {"depth", "train", "validation"} with accuracy scores. Do
    not touch the test set here.
    """
    raise NotImplementedError


def choose(rows):
    """Return the depth with the best validation score. If tied, take the first row."""
    raise NotImplementedError


def final_test_score(splits, depth, seed=0):
    """Train the chosen model on the training data and return its test accuracy."""
    raise NotImplementedError


def main():
    splits = split_three_ways(*make_data())
    rows = run_experiments(splits, [1, 2, 4, 6, 10, None])
    for row in rows:
        print(row)
    print("chosen:", choose(rows), "test:", final_test_score(splits, choose(rows)))


if __name__ == "__main__":
    main()
