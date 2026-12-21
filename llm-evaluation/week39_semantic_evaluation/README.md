# Week 39: Semantic and reference-based evaluation

**Learn:** Semantic similarity, reference-based metrics, rubric scoring and the limits of embedding similarity.

**Read:** [Sentence Transformers: semantic similarity](https://www.sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html), [Ragas: metrics](https://docs.ragas.io/en/stable/concepts/metrics/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week39.py
```

## 2. Assignment

Files: [grader_comparison.py](grader_comparison.py) and [data/labelled.json](data/labelled.json) (given)

Compare two ways of grading the same answers against human labels. Read every disagreement yourself, and record the false positives and false negatives in `notes.md`. If you can, add an embedding-based grader as a third.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
reference = "refunds take five days".split()
answer = "refunds take fifty days".split()
shared = len(set(reference) & set(answer))
print(shared / len(set(reference)))
```

<details><summary>Answer</summary>

```text
0.75
```

75% overlap, and the answer is wrong.

</details>

**Question 2**

```python
human = [1, 1, 0, 0]
grader = [1, 1, 1, 1]
print(sum(h == g for h, g in zip(human, grader)) / 4)
```

<details><summary>Answer</summary>

```text
0.5
```

A grader that passes everything still agrees with people half of the time here. Look at false passes, not only agreement.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why is a similarity threshold a decision rather than a fact?
2. For your task, is a false pass or a false fail worse?
3. When is a reference answer misleading?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] At least two graders are compared on labelled data
- [ ] I inspected the disagreements by hand
- [ ] Known limitations and examples are recorded, and scores are not treated as truth
