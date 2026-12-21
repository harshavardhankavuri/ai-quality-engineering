# Week 31: Transformers and attention

**Learn:** Transformer blocks, self-attention, query, key and value, positional information and context.

**Read:** [Hugging Face: how transformers work](https://huggingface.co/learn/llm-course/chapter1/4), [3Blue1Brown: attention](https://www.3blue1brown.com/lessons/attention)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week31.py
```

## 2. Assignment

File: [architecture.md](architecture.md)

Draw a simplified transformer data flow, explain attention with a small example and list what attention does not guarantee. The exercises calculate attention by hand, so you can use your own numbers in the example.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import math
scores = [2.0, 1.0, 0.0]
total = sum(math.exp(s) for s in scores)
print([round(math.exp(s) / total, 2) for s in scores])
```

<details><summary>Answer</summary>

```text
[0.67, 0.24, 0.09]
```

Softmax turns any scores into positive weights that add up to 1.

</details>

**Question 2**

```python
a = "dog bites man".split()
b = "man bites dog".split()
print(sorted(a) == sorted(b))
```

<details><summary>Answer</summary>

```text
True
```

Without positional information, attention would see the same set of words in both sentences.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Explain query, key and value using a search or library example.
2. Why does a model need positional information?
3. Why is it wrong to say that attention shows what the model "understands"?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The diagram is annotated and the glossary is complete
- [ ] I can explain the high-level flow without claiming that attention is human-like understanding
