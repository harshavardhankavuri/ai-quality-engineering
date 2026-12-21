# Phase 1: Python foundations

Weeks 1 to 9 of the AI Quality Engineer study guide. The goal is to become independently productive in Python by writing small programs.

## Set up

Run these in PowerShell from the `python-foundations` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks the activation script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` and try again. It applies only to that terminal.

On macOS or Linux, activate with `source .venv/bin/activate`.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until that week's checks pass.
3. Complete the assignment script and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Every check fails at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week01.py
```

Exercises are written as functions so they can be checked automatically. Until functions are covered in week 8, just replace `raise NotImplementedError` with your code and `return` the result.

The checks contain expected results but no solutions. Assignments in weeks 2 to 7 have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [01](week01_environment/README.md) | Environment, editor and first program | `hello.py` |
| [02](week02_data_types/README.md) | Variables and core data types | `order_calculator.py` |
| [03](week03_operators/README.md) | Operators and expressions | `duration_calculator.py` |
| [04](week04_conditions/README.md) | Conditions and branching | `result_classifier.py` |
| [05](week05_loops/README.md) | Loops and iteration | `run_summariser.py` |
| [06](week06_lists_tuples/README.md) | Lists and tuples | `case_collection.py` |
| [07](week07_dicts_sets/README.md) | Dictionaries and sets | `run_comparison.py` |
| [08](week08_functions/README.md) | Functions and decomposition | `report_tool.py` |
| [09](week09_files_json/README.md) | Exceptions, files and JSON | `analyser.py` |

After week 9, take the [Phase 1 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
python-foundations/
|-- weekNN_topic/
|   |-- README.md       guide, quiz and definition of done
|   |-- exercises.py    short exercises with automated checks
|   |-- <assignment>.py the week's main assignment
|   `-- notes.md        your evidence and answers
|-- checks/             automated checks (do not edit)
|-- assessment/         end-of-phase assessment
|-- PROGRESS.md         weekly tracker
`-- PHASE_REVIEW.md     end-of-phase retrospective
```

More practice: [Exercism Python track](https://exercism.org/tracks/python).
