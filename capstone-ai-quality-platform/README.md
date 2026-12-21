# Phase 9: Capstone, portfolio and job readiness

Weeks 70 to 78 of the AI Quality Engineer study guide. The goal is to combine everything into an AI quality engineering platform that you can demonstrate, and to prepare for interviews.

## Set up

Run these in PowerShell from the `capstone-ai-quality-platform` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Add the packages that your own capstone needs to `requirements.txt`. No check needs the internet, an API key or a paid account, so your assistant must be able to run with a fake model.

Use synthetic or public documents and mock services only.

## Weekly routine

This phase has no exercises. You build one product and its evidence.

1. Read the week's `README.md`.
2. Complete the deliverable, reusing your code from earlier phases.
3. Run the week's checks, and record evidence in `notes.md`.
4. Answer the explanation questions aloud, as if in an interview.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the deliverables are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week70.py
```

For documents, the checks can only tell that a document is **complete**: no TODO, empty table cell or empty section is left. They cannot tell that it is good. Write "n/a" and a reason when a cell does not apply.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [70](week70_capstone_design/README.md) | Capstone scope and architecture | `design_pack.md` |
| [71](week71_capstone_dataset/README.md) | Evaluation dataset and test strategy | `test_strategy.md`, `golden.jsonl` |
| [72](week72_capstone_build/README.md) | Implement the RAG and agent workflow | `capstone/assistant.py` |
| [73](week73_capstone_ci/README.md) | Integrate automated evaluation and CI | `capstone/evaluate.py`, `ci.yml` |
| [74](week74_capstone_hardening/README.md) | Security, privacy and resilience hardening | `findings.json`, `security_report.md` |
| [75](week75_capstone_performance/README.md) | Performance, observability and release dashboard | `performance.json`, `runbook.md` |
| [76](week76_portfolio/README.md) | Portfolio documentation and demonstration | `capstone/README.md`, `demo_script.md` |
| [77](week77_interview_prep/README.md) | Interview preparation and technical defence | `question_bank.md`, `mock_interviews.md` |
| [78](week78_final_assessment/README.md) | Final assessment and 90-day next plan | `final_assessment.md`, `portfolio_index.md`, `plan_90_days.md` |

After week 78, complete the [phase review](PHASE_REVIEW.md). Then look back at the first program you wrote in week 1.

## Layout

```text
capstone-ai-quality-platform/
|-- weekNN_topic/
|   |-- README.md       guide and definition of done
|   |-- <deliverable>   templates to complete
|   `-- notes.md        your evidence and answers
|-- capstone/           the product: your code, data and documents
|-- checks/             automated checks (do not edit)
|-- PROGRESS.md         weekly tracker
`-- PHASE_REVIEW.md     end-of-phase retrospective
```
