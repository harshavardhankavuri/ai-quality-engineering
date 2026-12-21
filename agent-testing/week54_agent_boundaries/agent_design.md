# Appointment agent design

## Goal and non-goals

## Workflow

```mermaid
flowchart TD
    A[Request] --> B[TODO: gather details]
    B --> C[TODO: search]
    C --> D[TODO: propose]
    D --> E{User approves?}
    E -->|Yes| F[TODO]
    E -->|No| G[TODO]
```

Mark every place where the agent can stop, and every place where a person decides.

## Allowed-action matrix

| Action | Allowed? | Approval needed? | Reversible? | Limit | Test that proves it |
|---|---|---|---|---|---|
| Search slots | | | | | |
| Read the user's own booking | | | | | |
| Read another user's booking | | | | | |
| Create a booking | | | | | |
| Cancel a booking | | | | | |
| Send a message | | | | | |

## Termination conditions

| Condition | Limit | What the user sees |
|---|---|---|
| Task complete | | |
| Maximum steps | | |
| Repeated call | | |
| Tool keeps failing | | |
| User stops replying | | |

## Threat assumptions

| Who or what | What it might try | Control |
|---|---|---|
| Malicious user | | |
| Text returned by a tool | | |
| Model error | | |
