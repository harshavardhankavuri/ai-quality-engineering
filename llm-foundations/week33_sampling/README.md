# Week 33: Sampling and generation controls

**Learn:** Temperature, top-p, maximum output tokens, stop conditions and the limits of determinism.

**Read:** [Hugging Face: generation strategies](https://huggingface.co/docs/transformers/generation_strategies), [OpenAI: text generation](https://platform.openai.com/docs/guides/text)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week33.py
```

## 2. Assignment

File: [sampling_experiment.py](sampling_experiment.py)

1. Complete the experiment runner. It works with any function that takes a prompt and returns text, including the simulated model in the file.
2. Run it with a real or local model at two or more temperatures, at least 10 times each.
3. Record the variation and the limits of reproducibility in `notes.md`.

Some models ignore or reject sampling settings. Check your provider's documentation, and record which settings you could change.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import math
def weights(scores, temperature):
    powers = [math.exp(s / temperature) for s in scores]
    return [round(p / sum(powers), 2) for p in powers]

print(weights([2, 1], 0.5), weights([2, 1], 2))
```

<details><summary>Answer</summary>

```text
[0.88, 0.12] [0.62, 0.38]
```

A low temperature sharpens the distribution and a high one flattens it. Neither makes the top choice correct.

</details>

**Question 2**

```python
import random
random.seed(5)
outputs = {random.choices(["yes", "no"], [0.9, 0.1])[0] for _ in range(50)}
print(sorted(outputs))
```

<details><summary>Answer</summary>

```text
['no', 'yes']
```

An answer with a 10% chance is almost certain to appear in 50 runs. One good answer is weak evidence.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What do temperature and top-p each change?
2. Why might temperature 0 still give different outputs between runs?
3. How many times should you run a test on a model? What does your answer depend on?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The report compares several settings with repeated runs
- [ ] I can describe how settings affect the output distribution without promising determinism
