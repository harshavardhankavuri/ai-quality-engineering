# Week 74: Security, privacy and resilience hardening

**Learn:** Running prompt-injection, access-control, output-validation, timeout, retry, rate-limit and dependency-failure tests.

**Read:** Your own suites from phase 8, and [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)

## 1. Assignment

Files: [findings.json](../capstone/findings.json) and [security_report.md](security_report.md)

Run your security and resilience suites against the capstone. Fix the highest-priority findings, add a regression test for each critical fix, and document the risks that you accept. Put the tests in `capstone/tests/`.

Each finding in the JSON list has `id`, `title`, `area`, `severity` (`critical`, `high`, `medium` or `low`), `disposition` (`fixed`, `accepted` or `open`), `reason` and `regression_test` (the name of a test function, or `""`).

```powershell
python -m pytest checks/test_week74.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Describe your most serious finding: cause, fix and the test that stops it from returning.
2. Which risk did you accept, and who would have to agree to that at work?
3. How do you know that your tests would detect an attack that works?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] No known critical issue is left without an explicit disposition
- [ ] Every fix for a critical issue has a regression test
- [ ] The remaining risks are documented
