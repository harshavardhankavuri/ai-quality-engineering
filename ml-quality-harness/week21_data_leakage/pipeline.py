"""Week 21 assignment: a safe preprocessing pipeline and a leakage demonstration.

Check your work:
    python -m pytest checks/test_week21.py
"""

import numpy as np


def build_pipeline(numeric, categorical):
    """Return an unfitted pipeline that ends with a classifier.

    numeric and categorical are lists of DataFrame column names.
    - numeric: fill missing values with the median, then scale
    - categorical: fill missing values, one-hot encode, ignore unseen categories
    """
    raise NotImplementedError


def make_noise(seed=0):
    """Return features and labels that are unrelated, so the true accuracy is 50%."""
    generator = np.random.default_rng(seed)
    return generator.normal(size=(100, 2000)), np.tile([0, 1], 50)


def leaky_score(features, labels):
    """Return mean cross-validated accuracy, done WRONG on purpose.

    Choose the best 20 features using every row, then cross-validate on them.
    Hint: SelectKBest and cross_val_score.
    """
    raise NotImplementedError


def honest_score(features, labels):
    """Return mean cross-validated accuracy, done correctly.

    Put the same feature selection inside a pipeline, so it sees training folds only.
    """
    raise NotImplementedError


def main():
    features, labels = make_noise()
    print(f"Leaky:  {leaky_score(features, labels):.2f}")
    print(f"Honest: {honest_score(features, labels):.2f}")


if __name__ == "__main__":
    main()
