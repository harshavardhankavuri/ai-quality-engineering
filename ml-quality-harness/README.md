# Phase 3: AI and machine-learning foundations

Weeks 19 to 27 of the AI Quality Engineer study guide. The goal is to understand what models learn, how they are evaluated and why model quality differs from conventional software quality.

## Set up

Run these in PowerShell from the `ml-quality-harness` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

All datasets are synthetic or ship with scikit-learn, so no check needs the internet. The exercises use plain Python so that you see the arithmetic. The assignments use scikit-learn.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week19.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [19](week19_ai_ml_map/README.md) | AI, ML and deep learning map | `concept_map.md` |
| [20](week20_supervised_unsupervised/README.md) | Supervised and unsupervised learning | `first_models.py` |
| [21](week21_data_leakage/README.md) | Data preparation and leakage | `pipeline.py` |
| [22](week22_classification_metrics/README.md) | Classification metrics | `metric_report.py` |
| [23](week23_regression/README.md) | Regression and error analysis | `regression_report.py` |
| [24](week24_neural_networks/README.md) | Neural network concepts | `tiny_network.py` |
| [25](week25_generalisation/README.md) | Training process and generalisation | `experiments.py` |
| [26](week26_nlp_foundations/README.md) | NLP foundations | `text_classifier.py` |
| [27](week27_ml_quality/README.md) | ML quality and reproducibility | `harness.py`, `model_card.md` |

After week 27, finish the [phase project](project/README.md), take the [Phase 3 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
ml-quality-harness/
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
