# Phase 7: AI agents, tool calling and MCP

Weeks 54 to 61 of the AI Quality Engineer study guide. The goal is to test AI workflows that keep state, plan, call tools and take actions, with a focus on correctness, permissions, recovery and human approval.

## Set up

Run these in PowerShell from the `agent-testing` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

No check needs the internet, an API key or a paid account. The "agent" in each check is a scripted function, so the results are always the same.

The whole phase uses one fictional service: booking appointments at the Riverside Clinic front desk. Use synthetic names and mock services only. Never connect practice code to a real calendar, inbox or payment system.

## Weekly routine

1. Read the week's `README.md` and its linked documentation.
2. Complete `exercises.py` until its checks pass.
3. Complete the assignment and record evidence in `notes.md`.
4. Answer the prediction and explanation questions.
5. Tick the definition of done, update [PROGRESS.md](PROGRESS.md) and commit.

Checks fail at first because the functions are empty. Run one week at a time:

```powershell
python -m pytest checks/test_week54.py
```

The checks contain expected results but no solutions. Documents, diagrams and live experiments have no automated checks: assess them against the definition of done.

## Weeks

| Week | Topic | Assignment |
|---|---|---|
| [54](week54_agent_boundaries/README.md) | Agent concepts and boundaries | `agent_design.md` |
| [55](week55_tool_schemas/README.md) | Function calling and tool schemas | `tools.py` |
| [56](week56_state_workflows/README.md) | State and workflow orchestration | `booking_flow.py` |
| [57](week57_agent_traces/README.md) | Agent evaluation and traces | `tracing.py` |
| [58](week58_failure_recovery/README.md) | Failure recovery and loop detection | `resilient_booking.py` |
| [59](week59_agent_memory/README.md) | Memory and context management | `memory_store.py` |
| [60](week60_mcp/README.md) | MCP fundamentals and security | `mcp_server.py` |
| [61](week61_human_approval/README.md) | Agent end-to-end acceptance and human approval | `appointment_agent.py` |

After week 61, finish the [phase project](project/README.md), take the [Phase 7 assessment](assessment/README.md) and complete the [phase review](PHASE_REVIEW.md).

## Layout

```text
agent-testing/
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
