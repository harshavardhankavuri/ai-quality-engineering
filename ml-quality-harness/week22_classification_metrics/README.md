# Week 22: Classification metrics

**Learn:** Confusion matrix, accuracy, precision, recall, specificity, F1, ROC-AUC and decision thresholds.

**Read:** [Google: classification](https://developers.google.com/machine-learning/crash-course/classification), [scikit-learn: metrics](https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week22.py
```

## 2. Assignment

File: [metric_report.py](metric_report.py)

Evaluate a classifier on balanced and imbalanced data, change the decision threshold and choose one from the business cost of each mistake. Write up the trade-off in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from sklearn.metrics import confusion_matrix
print(confusion_matrix([0, 0, 1, 1], [0, 1, 1, 1]))
```

<details><summary>Answer</summary>

```text
[[1 1]
 [0 2]]
```

Rows are actual classes and columns are predicted classes: 1 true negative, 1 false positive, 0 false negatives and 2 true positives.

</details>

**Question 2**

```python
from sklearn.metrics import accuracy_score, recall_score
actual, predicted = [0] * 95 + [1] * 5, [0] * 100
print(accuracy_score(actual, predicted), recall_score(actual, predicted))
```

<details><summary>Answer</summary>

```text
0.95 0.0
```

95% accurate, yet it misses every positive case.

</details>

**Question 3**

```python
scores = [0.2, 0.5, 0.9]
print([int(s >= 0.5) for s in scores], [int(s >= 0.6) for s in scores])
```

<details><summary>Answer</summary>

```text
[0, 1, 1] [0, 0, 1]
```

Raising the threshold predicts fewer positives. Recall can only fall or stay the same; precision often rises.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When does precision matter more than recall? Give a testing example of each.
2. Why can accuracy mislead on imbalanced data?
3. What does an ROC-AUC of 0.5 mean?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The report has a confusion matrix and a threshold comparison
- [ ] I can choose a metric from business risk rather than defaulting to accuracy
