# Phase 1 assessment

Take this after week 9 to decide whether you are ready for Phase 2. Allow about 2 hours, split over two sessions if needed.

**Rules:** work without your earlier solutions or AI-generated code. The official Python documentation is allowed.

| Part | Task | Time | File | Checks |
|---|---|---|---|---|
| A | Explain concepts without notes | 20 min | [answers.md](answers.md) | Self-assessed |
| B | Debug six broken functions | 30 min | [broken_report.py](broken_report.py) | `python -m pytest checks/test_assessment_b.py` |
| C | Build a flaky-test detector | 60 min | [flaky_detector.py](flaky_detector.py) | `python -m pytest checks/test_assessment_c.py` |
| D | Demonstrate your week 9 analyser | 10 min | Your analyser | Self-assessed |

For part B, read each docstring and find the root cause before you run the checks.

For part D, follow your own instructions in a new virtual environment. Show one valid file and three kinds of failure.

## Score yourself

Use evidence, not confidence.

| Score | Meaning | Evidence |
|---|---|---|
| 1 | Not yet | Needs step-by-step instructions; output is incomplete or unreliable |
| 2 | Developing | Works for a happy path; edge cases, tests or documentation are weak |
| 3 | Competent | Reproducible code, relevant tests, clear explanation, documented limitations |
| 4 | Strong | Good coverage, maintainable design, useful reporting, thoughtful trade-offs |
| 5 | Advanced | Others could adopt the approach, and you can defend it technically |

**Move on to Phase 2** when you score 3 or more in every category in `answers.md`. Repeat the related week for anything that scores 1.
