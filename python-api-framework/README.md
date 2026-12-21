# Phase 2: Python engineering and automation

Weeks 10 to 18 of the AI Quality Engineer study guide. The goal is to move from scripts to maintainable Python test software: pytest, API testing, typing, Git, Docker and CI.

## Set up

Run these in PowerShell from the `python-api-framework` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet. HTTP exercises use a local mock service. Week 18 also needs [Docker](https://docs.docker.com/get-started/) and a GitHub repository.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week10.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [10](week10_project_structure/README.md) | Modules, imports and project structure | `results-analyser/` |
| [11](week11_oop/README.md) | Object-oriented Python | `domain_model.py` |
| [12](week12_logging_debugging/README.md) | Exceptions, logging and debugging | `app_logging.py`, `broken_scenarios.py` |
| [13](week13_pytest_fundamentals/README.md) | pytest fundamentals | `test_validators.py` |
| [14](week14_pytest_parametrise/README.md) | pytest parametrisation and fixtures | `test_status_rules.py` |
| [15](week15_http_api_testing/README.md) | HTTP and REST API testing | `api_client.py` |
| [16](week16_schema_validation/README.md) | Schema validation and typed data | `models.py` |
| [17](week17_git_sql_data/README.md) | Git, SQL and test data | `test_data.py` |
| [18](week18_docker_ci/README.md) | Docker and CI pipeline | `Dockerfile`, `compose.yaml`, `ci.yml` |

After week 18, finish the [phase project](project/README.md), take the [Phase 2 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
python-api-framework/
|-- weekNN_topic/
|   |-- README.md       guide, quiz and definition of done
|   |-- exercises.py    short exercises with automated checks
|   |-- <assignment>    the week's main assignment
|   `-- notes.md        your evidence and answers
|-- checks/             automated checks (do not edit)
|-- assessment/         end-of-phase assessment
|-- project/            phase project brief and your project code
|-- PROGRESS.md         weekly tracker
`-- PHASE_REVIEW.md     end-of-phase retrospective
```
