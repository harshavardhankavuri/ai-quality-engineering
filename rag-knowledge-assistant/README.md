# Phase 6: RAG engineering and testing

Weeks 45 to 53 of the AI Quality Engineer study guide. The goal is to build a retrieval-augmented generation (RAG) application and to test every stage, from document ingestion to retrieval, generation and citations.

## Set up

Run these in PowerShell from the `rag-knowledge-assistant` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet, an API key or a paid account. The exercises build small versions of each stage, so that you can see what the libraries do.

The `corpus/` folder holds synthetic policies for a fictional company, Northwind Parcels. Add your own synthetic or public documents as you go. Never add employer or personal documents.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week45.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [45](week45_rag_architecture/README.md) | RAG architecture and use cases | `architecture.md` |
| [46](week46_ingestion/README.md) | Document ingestion and parsing | `ingest.py` |
| [47](week47_chunking/README.md) | Chunking and metadata strategy | `chunking.py` |
| [48](week48_vector_store/README.md) | Embeddings and vector storage | `vector_store.py` |
| [49](week49_retrieval/README.md) | Retrieval, filters and reranking | `retriever.py` |
| [50](week50_rag_generation/README.md) | RAG answer generation and citations | `rag_answer.py` |
| [51](week51_rag_evaluation/README.md) | RAG evaluation with Ragas | `rag_eval.py` |
| [52](week52_rag_security/README.md) | RAG security, privacy and document permissions | `secure_index.py` |
| [53](week53_rag_release/README.md) | RAG regression, operations and release | `release_check.py` |

After week 53, finish the [phase project](project/README.md), take the [Phase 6 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
rag-knowledge-assistant/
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
