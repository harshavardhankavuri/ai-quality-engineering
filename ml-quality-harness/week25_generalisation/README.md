# Week 25: Training process and generalisation

**Learn:** Epochs, batches, gradient descent, validation data, overfitting, underfitting and regularisation.

**Read:** [Google: overfitting](https://developers.google.com/machine-learning/crash-course/overfitting), [scikit-learn: underfitting and overfitting](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week25.py
```

## 2. Assignment

File: [experiments.py](experiments.py)

Train models of different complexity on the same noisy data. Compare the training and validation scores, diagnose each model and choose one with evidence.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import math
print(math.ceil(1000 / 64) * 5)
```

<details><summary>Answer</summary>

```text
80
```

1,000 rows in batches of 64 make 16 batches, the last one smaller. Five epochs make 80 weight updates.

</details>

**Question 2**

```python
from sklearn.datasets import make_classification
from sklearn.tree import DecisionTreeClassifier
x, y = make_classification(n_samples=200, flip_y=0.4, random_state=0)
print(DecisionTreeClassifier(random_state=0).fit(x, y).score(x, y))
```

<details><summary>Answer</summary>

```text
1.0
```

An unlimited tree memorises the training data, including the wrong labels. This score says nothing about new data.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a batch, a step and an epoch?
2. What evidence shows overfitting? What evidence shows underfitting?
3. Why do you need a test set as well as a validation set?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The experiment table compares training and validation performance
- [ ] I can identify overfitting from evidence and propose a suitable fix
- [ ] The test set was used once, after I chose the model
