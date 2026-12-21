# Project 1: Python API automation framework

Show that you can build maintainable test infrastructure, not just isolated API checks. Keep the project code in this folder.

## What to reuse

| Part | Built in |
|---|---|
| Package layout | Week 10 |
| Domain model | Week 11 |
| Configuration, logging and redaction | Week 12 |
| Fixtures and parametrised tests | Weeks 13 and 14 |
| HTTP client | Week 15 |
| Schema models | Week 16 |
| Synthetic test data | Week 17 |
| Docker and CI | Week 18 |

Copy your own code in and refactor it. Use the week 15 mock service or a public practice API as the system under test.

## Build requirements

- [ ] Configuration is separate from code; secrets come from environment variables
- [ ] HTTPX client wrapper with timeouts and bounded error handling
- [ ] pytest fixtures, parametrised tests, markers and reusable assertions
- [ ] Positive, negative, boundary, authentication and schema tests
- [ ] Synthetic test data only
- [ ] Docker execution and a GitHub Actions workflow
- [ ] Readable test reports, logs and setup documentation

## Acceptance criteria

- [ ] A fresh clone works by following the README
- [ ] At least 30 meaningful tests across several categories
- [ ] CI fails when a test fails, and stores a report
- [ ] No hard-coded credentials or real personal data
- [ ] Code is modular, typed where useful and maintainable

## Suggested structure

```text
project/
|-- pyproject.toml
|-- Dockerfile
|-- compose.yaml
|-- src/api_framework/
|   |-- config.py
|   |-- client.py
|   |-- models.py
|   `-- logging_setup.py
`-- tests/
    |-- conftest.py
    |-- test_users_positive.py
    |-- test_users_negative.py
    |-- test_auth.py
    `-- test_contract.py
```

Replace this brief with your own project README when you finish. State the problem, architecture, setup, evidence and limitations.
