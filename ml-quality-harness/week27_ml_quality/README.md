# Week 27: ML quality and reproducibility

**Learn:** Random seeds, model artefacts, versioning, reproducible pipelines, drift concepts and model cards.

**Read:** [scikit-learn: controlling randomness](https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness), [scikit-learn: model persistence](https://scikit-learn.org/stable/model_persistence.html), [Model cards](https://huggingface.co/docs/hub/model-cards)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week27.py
```

## 2. Assignment

Files: [harness.py](harness.py), [model_card.md](model_card.md)

Build a harness that trains a model, evaluates it on held-out data, checks explicit thresholds and writes a report. Then complete the model card and use both in [Project 2A](../project/README.md).

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import random
random.seed(1)
first = random.random()
second = random.random()
random.seed(1)
print(first == random.random(), first == second)
```

<details><summary>Answer</summary>

```text
True False
```

Seeding restarts the sequence. It does not make every call return the same number.

</details>

**Question 2**

```python
import hashlib, json
a = json.dumps({"seed": 1, "depth": 3}, sort_keys=True)
b = json.dumps({"depth": 3, "seed": 1}, sort_keys=True)
print(hashlib.sha256(a.encode()).hexdigest() == hashlib.sha256(b.encode()).hexdigest())
```

<details><summary>Answer</summary>

```text
True
```

Sort the keys before hashing, so the same settings always give the same fingerprint.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What do you need to record to reproduce a model run exactly? What can still differ?
2. What is the difference between data drift and concept drift?
3. Who reads a model card, and what decision does it help them make?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The run is reproducible
- [ ] Thresholds are explicit
- [ ] Model limitations and dataset provenance are documented
