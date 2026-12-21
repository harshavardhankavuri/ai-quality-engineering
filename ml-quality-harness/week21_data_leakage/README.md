# Week 21: Data preparation and leakage

**Learn:** Missing values, categorical encoding, scaling, outliers, class imbalance and data leakage.

**Read:** [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html), [ColumnTransformer](https://scikit-learn.org/stable/modules/compose.html#columntransformer-for-heterogeneous-data), [Imputation](https://scikit-learn.org/stable/modules/impute.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week21.py
```

## 2. Assignment

File: [pipeline.py](pipeline.py)

1. Build a preprocessing pipeline that copes with missing values, text categories and unseen categories.
2. Demonstrate leakage. The labels are random, so no honest model can beat 50%. Selecting features before splitting makes the score look good anyway.
3. Write a leakage note in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler().fit(np.array([[0.0], [10.0]]))
print(scaler.transform([[20.0]]))
```

<details><summary>Answer</summary>

```text
[[3.]]
```

The training mean is 5 and the standard deviation is 5, so 20 becomes 3. The scaler reuses what it learned from the training data.

</details>

**Question 2**

```python
from sklearn.preprocessing import OneHotEncoder
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False).fit([["api"], ["ui"]])
print(encoder.transform([["ui"], ["mobile"]]))
```

<details><summary>Answer</summary>

```text
[[0. 1.]
 [0. 0.]]
```

An unseen category becomes all zeros. With the default setting it would raise an error.

</details>

**Question 3**

```python
import pandas as pd
data = pd.Series([1.0, None, 3.0, 100.0])
print(data.median(), round(data.mean(), 2))
```

<details><summary>Answer</summary>

```text
3.0 34.67
```

pandas skips missing values. The outlier moves the mean far more than the median.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is data leakage? Give an example involving time and one involving duplicates.
2. Why must a scaler be fitted on training data only?
3. How does a pipeline prevent leakage during cross-validation?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Transformations are fitted only on training data
- [ ] Data assumptions are documented
- [ ] My leakage note includes both scores and explains the gap
