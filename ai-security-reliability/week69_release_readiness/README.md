# Week 69: Production readiness and release assessment

**Learn:** Release gates, rollback, model and prompt versioning, drift, incident response and change management.

**Read:** [Google SRE: release engineering](https://sre.google/sre-book/release-engineering/), [NIST AI RMF: generative AI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week69.py
```

## 2. Assignment

Files: [release_gate.py](release_gate.py) and [release_pack.md](release_pack.md)

Run a release simulation. Change the prompt, the model or the corpus, run the regression, security and performance suites, review the risks and write a go or no-go decision. Then practise the rollback and time it.

This completes [Project 4](../project/README.md).

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
current = {"prompt": 4, "model": "m2", "corpus": "c9"}
previous = {"prompt": 3, "model": "m1", "corpus": "c9"}
print([k for k in current if current[k] != previous[k]])
```

<details><summary>Answer</summary>

```text
['prompt', 'model']
```

Two things changed together. If quality falls, you cannot tell which one caused it. Change one at a time, or test each alone.

</details>

**Question 2**

```python
passed = {"regression": True, "security": None, "performance": True}
print(all(passed.values()), all(v is not False for v in passed.values()))
```

<details><summary>Answer</summary>

```text
False True
```

`None` means that the security suite never ran. The second expression would let the release through.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes a go or no-go decision evidence-based?
2. What exactly must you roll back in an AI system? Is redeploying the code enough?
3. How would you notice quality drift in production without any errors?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The release decision is based on evidence
- [ ] Critical risks block release
- [ ] The rollback steps and the owners are explicit
