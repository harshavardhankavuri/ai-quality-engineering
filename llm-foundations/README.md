# Phase 4: LLM and generative-AI foundations

Weeks 28 to 35 of the AI Quality Engineer study guide. The goal is to understand how LLM applications work, and to learn to call models, manage prompts, validate outputs and observe cost and latency.

## Set up

Run these in PowerShell from the `llm-foundations` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet, an API key or a paid account. The exercises build small versions of each idea, and the API weeks use fake responses.

For the live experiments, use any provider or a local model. Before you start:

- Set a spending limit with the provider.
- Put the key in an environment variable. Never commit it.
- Send only synthetic or public text.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week28.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [28](week28_nlp_to_genai/README.md) | NLP to generative AI | `explainer.md` |
| [29](week29_tokenisation/README.md) | Tokens and tokenisation | `tokeniser.py` |
| [30](week30_embeddings/README.md) | Embeddings and semantic similarity | `similarity.py` |
| [31](week31_attention/README.md) | Transformers and attention | `architecture.md` |
| [32](week32_prompt_structure/README.md) | Prompt structure and instruction hierarchy | `prompt_library.py`, `prompts/` |
| [33](week33_sampling/README.md) | Sampling and generation controls | `sampling_experiment.py` |
| [34](week34_llm_api_client/README.md) | LLM API integration | `llm_client.py` |
| [35](week35_structured_output/README.md) | Structured outputs, tool calls and telemetry | `behaviour_analyser.py` |

After week 35, finish the [phase project](project/README.md), take the [Phase 4 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
llm-foundations/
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
