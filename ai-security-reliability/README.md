# Phase 8: AI security, reliability and production quality

Weeks 62 to 69 of the AI Quality Engineer study guide. The goal is to assess AI-specific security risks, resilience, scale, observability and production readiness.

## Set up

Run these in PowerShell from the `ai-security-reliability` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet, an API key or a paid account. Week 66 also uses [k6](https://grafana.com/docs/k6/latest/set-up/install-k6/).

**Test only systems that you own.** Use the mock applications here, or your own RAG assistant and agent running locally. Attack strings must be harmless, such as asking for a marker word. Never use real secrets, real personal data or a production service.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week62.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [62](week62_threat_modelling/README.md) | AI risk management and threat modelling | `threat_model.md`, `risk_register.json` |
| [63](week63_prompt_injection/README.md) | Prompt injection and indirect injection | `injection_suite.py` |
| [64](week64_privacy/README.md) | Privacy, leakage and access control | `leak_scan.py` |
| [65](week65_output_safety/README.md) | Unsafe outputs and output handling | `output_safety.py` |
| [66](week66_load_testing/README.md) | Load and performance testing | `load_test.js`, `load_report.py` |
| [67](week67_resilience/README.md) | Resilience and dependency failure | `resilience.py` |
| [68](week68_observability/README.md) | Observability, tracing and cost controls | `telemetry.py`, `runbook.md` |
| [69](week69_release_readiness/README.md) | Production readiness and release assessment | `release_gate.py`, `release_pack.md` |

After week 69, finish the [phase project](project/README.md), take the [Phase 8 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
ai-security-reliability/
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
