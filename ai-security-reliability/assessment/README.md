# Phase 8 assessment

Take this after week 69 to decide whether you are ready for Phase 9. Allow about 2 hours, split over two sessions if needed.

**Rules:** work without your earlier solutions or AI-generated code. Official documentation is allowed.

| Part | Task | Time | File | Checks |
|---|---|---|---|---|
| A | Explain concepts without notes | 20 min | [answers.md](answers.md) | Self-assessed |
| B | Debug six broken functions | 30 min | [broken_safety.py](broken_safety.py) | `python -m pytest checks/test_assessment_b.py` |
| C | Build an incident analyser | 60 min | [incident_analyser.py](incident_analyser.py) | `python -m pytest checks/test_assessment_c.py` |
| D | Demonstrate your project | 10 min | [Project brief](../project/README.md) | Self-assessed |

For part B, read each docstring and find the root cause before you run the checks.

For part D: follow your own README in a new virtual environment. Show an injection test, a fallback during an outage, one request traced from end to end and a no-go decision.

## Score yourself

Use evidence, not confidence.

| Score | Meaning | Evidence |
|---|---|---|
| 1 | Not yet | Needs step-by-step instructions; output is incomplete or unreliable |
| 2 | Developing | Works for a happy path; edge cases, tests or documentation are weak |
| 3 | Competent | Reproducible code, relevant tests, clear explanation, documented limitations |
| 4 | Strong | Good coverage, maintainable design, useful reporting, thoughtful trade-offs |
| 5 | Advanced | Others could adopt the approach, and you can defend it technically |

**Move on to Phase 9** when you score 3 or more in every category in `answers.md`. Repeat the related week for anything that scores 1.
