# Phase 6 assessment

Take this after week 53 to decide whether you are ready for Phase 7. Allow about 2 hours, split over two sessions if needed.

**Rules:** work without your earlier solutions or AI-generated code. Official documentation is allowed.

| Part | Task | Time | File | Checks |
|---|---|---|---|---|
| A | Explain concepts without notes | 20 min | [answers.md](answers.md) | Self-assessed |
| B | Debug six broken functions | 30 min | [broken_rag.py](broken_rag.py) | `python -m pytest checks/test_assessment_b.py` |
| C | Build a corpus quality audit | 60 min | [corpus_audit.py](corpus_audit.py) | `python -m pytest checks/test_assessment_c.py` |
| D | Demonstrate your project | 10 min | [Project brief](../project/README.md) | Self-assessed |

For part B, read each docstring and find the root cause before you run the checks.

For part D: follow your own README in a new virtual environment. Show a cited answer, an abstention, a blocked cross-role query and a document deletion.

## Score yourself

Use evidence, not confidence.

| Score | Meaning | Evidence |
|---|---|---|
| 1 | Not yet | Needs step-by-step instructions; output is incomplete or unreliable |
| 2 | Developing | Works for a happy path; edge cases, tests or documentation are weak |
| 3 | Competent | Reproducible code, relevant tests, clear explanation, documented limitations |
| 4 | Strong | Good coverage, maintainable design, useful reporting, thoughtful trade-offs |
| 5 | Advanced | Others could adopt the approach, and you can defend it technically |

**Move on to Phase 7** when you score 3 or more in every category in `answers.md`. Repeat the related week for anything that scores 1.
