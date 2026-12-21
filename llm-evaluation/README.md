# Phase 5: LLM quality and evaluation engineering

Weeks 36 to 44 of the AI Quality Engineer study guide. The goal is to build systematic, repeatable evaluation for probabilistic outputs: datasets, rubrics, graders, regression suites and quality gates.

## Set up

Run these in PowerShell from the `llm-evaluation` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet, an API key or a paid account. Week 43 also uses [Promptfoo](https://www.promptfoo.dev/docs/), which needs [Node.js](https://nodejs.org/).

For live evaluations, set a spending limit first, keep keys in environment variables and send only synthetic or public text.

Choose **one narrow task** in week 36, such as policy questions or bug-report extraction, and use it for the whole phase.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week36.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [36](week36_quality_model/README.md) | Define an LLM quality model | `quality_model.md` |
| [37](week37_golden_dataset/README.md) | Build a golden evaluation dataset | `dataset.py`, `data/golden.jsonl` |
| [38](week38_deterministic_graders/README.md) | Deterministic checks and schema validation | `graders.py` |
| [39](week39_semantic_evaluation/README.md) | Semantic and reference-based evaluation | `grader_comparison.py` |
| [40](week40_llm_judge/README.md) | LLM-as-a-judge design | `judge.py`, `rubric.md` |
| [41](week41_groundedness/README.md) | Hallucination, groundedness and refusal tests | `groundedness.py` |
| [42](week42_robustness/README.md) | Robustness, consistency and metamorphic testing | `robustness.py` |
| [43](week43_promptfoo/README.md) | Promptfoo and regression workflows | `promptfooconfig.yaml` |
| [44](week44_quality_gate/README.md) | Evaluation quality gate and reporting | `quality_gate.py` |

After week 44, finish the [phase project](project/README.md), take the [Phase 5 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
llm-evaluation/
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
