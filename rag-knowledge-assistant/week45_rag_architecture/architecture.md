# Policy assistant architecture

## Diagram

Complete the diagram. Mark where untrusted content enters.

```mermaid
flowchart LR
    subgraph Offline
        D[Documents] --> I[TODO: ingestion]
        I --> X[(TODO: index)]
    end
    subgraph Online
        Q[Question] --> R[TODO: retrieval]
        X --> R
        R --> P[TODO: prompt and context]
        P --> G[TODO: generation]
        G --> A[Response]
    end
```

## Components

| Component | Input | Output | How it can fail | How a user would notice |
|---|---|---|---|---|
| Ingestion | | | | |
| Index | | | | |
| Retrieval | | | | |
| Prompt and context | | | | |
| Generation | | | | |
| Response | | | | |

## Trust boundaries

| Boundary | What crosses it | Why it is not trusted | Control |
|---|---|---|---|
| | | | |

## Risk register

| ID | Risk | Stage | Likelihood | Impact | Mitigation | Test that detects it |
|---|---|---|---|---|---|---|
| R1 | | | | | | |
| R2 | | | | | | |
| R3 | | | | | | |
| R4 | | | | | | |
| R5 | | | | | | |
