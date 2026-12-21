# Week 43: Promptfoo and regression workflows

**Learn:** Promptfoo configuration, assertions, provider setup, evaluation datasets, red-team plugins and CI use.

**Read:** [Promptfoo: getting started](https://www.promptfoo.dev/docs/getting-started/), [Configuration](https://www.promptfoo.dev/docs/configuration/guide/), [Assertions](https://www.promptfoo.dev/docs/configuration/expected-outputs/), [Python provider](https://www.promptfoo.dev/docs/providers/python/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week43.py
```

## 2. Assignment

Files: [promptfooconfig.yaml](promptfooconfig.yaml) and [fake_provider.py](fake_provider.py) (given)

Move a representative part of your tests into Promptfoo, compare two prompts and create a regression report. Start with the fake provider, which is free and works offline:

```powershell
cd week43_promptfoo
npx promptfoo@latest eval -o output/results.json
npx promptfoo@latest view
```

Promptfoo must find Python. If it does not, set `PROMPTFOO_PYTHON` to the path of your `.venv` Python. Then add a real provider, with its key in an environment variable.

Use red-team plugins only against an application that you own.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import yaml
config = yaml.safe_load("""
defaultTest:
  assert:
    - type: latency
      threshold: 2000
tests:
  - vars: {question: Hi}
""")
print(config["defaultTest"]["assert"][0]["threshold"])
```

<details><summary>Answer</summary>

```text
2000
```

Promptfoo applies `defaultTest` to every test, so shared rules are written once.

</details>

**Question 2**

```python
baseline = {"A": True, "B": True, "C": False}
current = {"A": True, "B": False, "C": True}
print(sum(baseline.values()), sum(current.values()))
```

<details><summary>Answer</summary>

```text
2 2
```

The totals match, but B regressed. Compare case by case, not only the totals.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which of your checks belong in pytest, and which in Promptfoo?
2. How do you stop provider keys from reaching the repository and the CI logs?
3. What makes a baseline trustworthy?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] A single command runs the evaluation
- [ ] Provider secrets stay outside the repository
- [ ] Comparisons with the baseline are visible
