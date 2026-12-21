"""Week 27 assignment: a reproducible ML quality harness.

Run it from the ml-quality-harness folder:
    python week27_ml_quality/harness.py --output-dir output

Check your work:
    python -m pytest checks/test_week27.py
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import sklearn
from sklearn.datasets import load_breast_cancer

# Choose your own values, and justify them in notes.md.
MINIMUMS = {"f1": 0.9, "recall": 0.9, "precision": 0.9}


def validate_features(features):
    """Return a list of problems, as strings. An empty list means the data is usable.

    Report: not a two-dimensional table, no rows, missing values (NaN), and
    infinite values. features is a NumPy array.
    """
    raise NotImplementedError


def run(features, labels, seed=42):
    """Train, evaluate on held-out data and return a report dictionary.

    Keys:
      "seed", "sklearn_version", "train_rows", "test_rows"
      "baseline" and "model": each {"precision", "recall", "f1"}, as floats
    Invalid features raise ValueError. The same inputs and seed give the same report.
    """
    raise NotImplementedError


def quality_gate(report, minimums):
    """Return a list of reasons to block release. An empty list means it passed.

    Block for each model metric below its minimum, naming the metric, and if the
    model's F1 does not beat the baseline's F1.
    """
    raise NotImplementedError


def main(argv=None):
    """Run the harness on the breast cancer dataset that ships with scikit-learn.

    Write report.json to --output-dir, including the gate reasons under "blocked_by".
    Return 0 if the gate passes, otherwise 1.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
