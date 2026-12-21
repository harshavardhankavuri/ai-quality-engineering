# Week 20: Supervised and unsupervised learning

**Learn:** Labelled and unlabelled data, features, classification, regression, clustering and train/test splits.

**Read:** [Supervised learning](https://developers.google.com/machine-learning/intro-to-ml/supervised), [scikit-learn: getting started](https://scikit-learn.org/stable/getting_started.html), [Clustering](https://scikit-learn.org/stable/modules/clustering.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week20.py
```

## 2. Assignment

File: [first_models.py](first_models.py)

Use the public iris dataset that ships with scikit-learn. Describe the data, train a classifier, compare it with a baseline and then cluster the same data without labels.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from sklearn.model_selection import train_test_split
train, test = train_test_split(list(range(10)), test_size=0.3, random_state=0)
print(len(train), len(test), set(train) & set(test))
```

<details><summary>Answer</summary>

```text
7 3 set()
```

The two sets never overlap, so the test set measures performance on unseen data.

</details>

**Question 2**

```python
from sklearn.dummy import DummyClassifier
model = DummyClassifier(strategy="most_frequent").fit([[0], [1], [2]], ["a", "a", "b"])
print(model.predict([[99], [-5]]))
```

<details><summary>Answer</summary>

```text
['a' 'a']
```

This baseline ignores the features and always predicts the most common label. A useful model must beat it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the model learning in your classifier? What does the clustering model learn instead?
2. What is each data split for?
3. Why are cluster numbers not the same thing as class labels?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The dataset is described, with its features, labels and problem type
- [ ] I can explain what the model learns and what each split is for
- [ ] The classifier is compared with a baseline
