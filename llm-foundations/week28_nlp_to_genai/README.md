# Week 28: NLP to generative AI

**Learn:** Language modelling, next-token prediction, pretraining, instruction tuning and chat completion.

**Read:** [Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter1/1), [3Blue1Brown: neural networks](https://www.3blue1brown.com/topics/neural-networks)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week28.py
```

## 2. Assignment

File: [explainer.md](explainer.md)

Explain in plain language how an LLM generates a response. Compare a rules-based chatbot, a classifier and a generative assistant.

The exercises build the smallest useful language model: one that predicts the next word by counting pairs.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from collections import Counter
words = "the test passed the test failed the build".split()
print(Counter(zip(words, words[1:])).most_common(1))
```

<details><summary>Answer</summary>

```text
[(('the', 'test'), 2)]
```

"the test" appears twice. A model trained on this text would expect "test" after "the".

</details>

**Question 2**

```python
probabilities = {"passed": 0.6, "failed": 0.4}
print(max(probabilities, key=probabilities.get))
```

<details><summary>Answer</summary>

```text
passed
```

Always taking the most likely word is called greedy decoding. It chooses what is common in the training text, not what is true.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What does "predict the next token" mean, and how does that produce a whole answer?
2. What is the difference between pretraining and instruction tuning?
3. What is the difference between a model and an application built around it?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The explainer includes examples
- [ ] I can distinguish a model from an application built around the model
