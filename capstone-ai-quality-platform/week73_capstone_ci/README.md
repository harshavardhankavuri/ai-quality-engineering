# Week 73: Integrate automated evaluation and CI

**Learn:** Connecting pytest, deterministic checks, Promptfoo and Ragas where they fit, with controlled live tests and report artifacts.

**Read:** [GitHub Actions: manual runs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [GitHub Actions: secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)

## 1. Assignment

Files: [evaluate.py](../capstone/evaluate.py) and [ci.yml](ci.yml)

1. Complete the evaluation runner and its quality gate.
2. Write the workflow, with separate jobs for tests, offline evaluation, security and live evaluation.
3. Copy it to `.github/workflows/` at the root of the repository, and prove that a critical failure turns the build red.

```powershell
python -m pytest checks/test_week73.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which tests run on every pull request, and which only on demand? Why?
2. How is the cost of live evaluation limited?
3. The evaluation is red and the unit tests are green. What do you do first?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Critical tests block release
- [ ] Live model spending is controlled
- [ ] The baseline and the report are retained
