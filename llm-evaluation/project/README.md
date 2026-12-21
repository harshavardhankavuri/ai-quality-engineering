# Project 2B: LLM evaluation framework

Show a repeatable way to evaluate model outputs that are not deterministic. Keep the project code in this folder.

## What to reuse

| Part | Built in |
|---|---|
| Quality model and acceptance criteria | Week 36 |
| Versioned dataset | Week 37 |
| Deterministic graders | Week 38 |
| Grader comparison | Week 39 |
| Judge and calibration | Week 40 |
| Groundedness and refusal checks | Week 41 |
| Robustness suite | Week 42 |
| Promptfoo configuration | Week 43 |
| Quality gate and report | Week 44 |

## Build requirements

- [ ] A versioned dataset with at least 100 cases by release
- [ ] Deterministic checks for schemas, required fields and hard constraints
- [ ] A rubric-based judge for selected qualitative dimensions
- [ ] A human-reviewed calibration subset with disagreement analysis
- [ ] Repeated-run consistency and robustness tests
- [ ] Latency, token usage and cost capture
- [ ] Prompt and model version tracking, and a CI quality gate

## Acceptance criteria

- [ ] Critical failures block release
- [ ] Judge outputs are validated and calibrated against human labels
- [ ] The report separates deterministic, model-judged and human-reviewed results
- [ ] Live API tests have a cost limit and are not required for every pull request

Replace this brief with your own project README when you finish. State the problem, architecture, setup, evidence and limitations.
