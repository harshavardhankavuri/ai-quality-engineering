# Week 19: AI, ML and deep learning map

**Learn:** AI, machine learning, deep learning, generative AI and rule-based systems, with common uses and limits.

**Read:** [Google: what is machine learning?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml), [3Blue1Brown: neural networks](https://www.3blue1brown.com/topics/neural-networks)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week19.py
```

## 2. Assignment

File: [concept_map.md](concept_map.md)

Draw a one-page concept map, classify 15 systems and write a glossary. Explain the ambiguous cases: the reasoning matters more than the label.

The exercises compare a rule that you write with a rule that is learned from data.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
emails = ["WIN a prize", "Winter sale", "Lunch?"]
print([("win" in email.lower()) for email in emails])
```

<details><summary>Answer</summary>

```text
[True, True, False]
```

The rule also matches "Winter". Hand-written rules are easy to explain but easy to fool.

</details>

**Question 2**

```python
labels = ["ok"] * 98 + ["fraud"] * 2
guesses = ["ok"] * 100
print(sum(a == b for a, b in zip(labels, guesses)) / len(labels))
```

<details><summary>Answer</summary>

```text
0.98
```

A system that never finds fraud is 98% accurate. High accuracy alone proves little.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. How do AI, ML, deep learning and generative AI relate? Why are they not synonyms?
2. When is a rule-based system a better choice than ML?
3. How does testing a learned system differ from testing a rule-based one?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The concept map and glossary are in the repository
- [ ] All 15 systems are classified, with a reason for each
- [ ] I can explain how AI, ML and deep learning relate without treating them as synonyms
