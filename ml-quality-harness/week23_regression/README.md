# Week 23: Regression and error analysis

**Learn:** MAE, MSE, RMSE, R-squared, residuals and baseline comparison.

**Read:** [Google: linear regression](https://developers.google.com/machine-learning/crash-course/linear-regression), [scikit-learn: regression metrics](https://scikit-learn.org/stable/modules/model_evaluation.html#regression-metrics)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week23.py
```

## 2. Assignment

File: [regression_report.py](regression_report.py)

Predict how long a test suite takes to run, using the synthetic data in the file. Compare the model with a naive baseline, study the residuals and find the segment where it performs worst.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
errors = [1, 1, 1, 9]
mae = sum(errors) / 4
rmse = (sum(e * e for e in errors) / 4) ** 0.5
print(mae, round(rmse, 2))
```

<details><summary>Answer</summary>

```text
3.0 4.58
```

RMSE squares the errors, so one large miss counts for much more.

</details>

**Question 2**

```python
from sklearn.metrics import r2_score
print(r2_score([1, 2, 3], [2, 2, 2]), r2_score([1, 2, 3], [3, 2, 1]))
```

<details><summary>Answer</summary>

```text
0.0 -3.0
```

Always predicting the mean scores 0. A model worse than that scores below 0.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When would you report MAE rather than RMSE?
2. What does a pattern in the residuals tell you?
3. Why can a good overall score hide a serious problem?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Metrics are calculated correctly
- [ ] My conclusions refer to the test set, not the training results
- [ ] I identified the segment with the largest errors and suggested a cause
