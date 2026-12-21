# Phase 2 assessment

Take this after week 18 to decide whether you are ready for Phase 3. Allow about 2 hours, split over two sessions if needed.

**Rules:** work without your earlier solutions or AI-generated code. Official documentation is allowed.

| Part | Task | Time | File | Checks |
|---|---|---|---|---|
| A | Explain concepts without notes | 20 min | [answers.md](answers.md) | Self-assessed |
| B | Debug six broken functions | 30 min | [broken_client.py](broken_client.py) | `python -m pytest checks/test_assessment_b.py` |
| C | Build an API smoke-test runner | 60 min | [smoke_runner.py](smoke_runner.py) | `python -m pytest checks/test_assessment_c.py` |
| D | Demonstrate your project | 10 min | [Project brief](../project/README.md) | Self-assessed |

For part B, read each docstring and find the root cause before you run the checks.

For part D: follow your own README from a fresh clone. Show a passing run, a failing CI run with its report, and how a timeout is reported.

## Score yourself

Use evidence, not confidence.

| Score | Meaning | Evidence |
|---|---|---|
| 1 | Not yet | Needs step-by-step instructions; output is incomplete or unreliable |
| 2 | Developing | Works for a happy path; edge cases, tests or documentation are weak |
| 3 | Competent | Reproducible code, relevant tests, clear explanation, documented limitations |
| 4 | Strong | Good coverage, maintainable design, useful reporting, thoughtful trade-offs |
| 5 | Advanced | Others could adopt the approach, and you can defend it technically |

**Move on to Phase 3** when you score 3 or more in every category in `answers.md`. Repeat the related week for anything that scores 1.
