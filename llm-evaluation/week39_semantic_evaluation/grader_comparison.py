"""Week 39 assignment: compare graders with human labels.

Run it from the llm-evaluation folder:
    python week39_semantic_evaluation/grader_comparison.py

Check your work:
    python -m pytest checks/test_week39.py
"""

import json
from pathlib import Path

try:
    from week39_semantic_evaluation.exercises import compare_with_humans, token_f1, words
except ModuleNotFoundError:  # when this file is run directly
    from exercises import compare_with_humans, token_f1, words

LABELLED = Path(__file__).parent / "data" / "labelled.json"


def load_labelled(path=LABELLED):
    return json.loads(path.read_text(encoding="utf-8"))


def similarity_grader(threshold):
    """Return a grader: a function that takes a row and returns True when token_f1 of
    its reference and answer is at or above the threshold."""
    raise NotImplementedError


def facts_grader(row):
    """Return True if every item in row["facts"] is one of the words in the answer."""
    raise NotImplementedError


def evaluate(rows, grader):
    """Return the compare_with_humans() result plus "disagreements", a list of row IDs."""
    raise NotImplementedError


def best_threshold(rows, thresholds):
    """Return the threshold whose similarity grader has the fewest false passes.

    Break ties by the fewest false fails, then by the lowest threshold.
    """
    raise NotImplementedError


def main():
    rows = load_labelled()
    for threshold in (0.3, 0.5, 0.7, 0.9):
        print(f"similarity >= {threshold}:", evaluate(rows, similarity_grader(threshold)))
    print("required facts:", evaluate(rows, facts_grader))


if __name__ == "__main__":
    main()
