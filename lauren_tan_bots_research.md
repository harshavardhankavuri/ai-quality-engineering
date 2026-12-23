# Lauren Tan’s bots: research and setup guide

**Research date:** 2026-12-22  
**Scope:** Publicly described workflows associated with Lauren Tan (`@poteto`), Grok Bot, and her coding-agent practices. This is a synthesis, not a claim to know private implementation details.

## Executive summary

Lauren Tan’s public material points to a practical pattern: give persistent agents clear jobs, connect only the tools needed for those jobs, separate broad context gathering from coding execution, and make the result verifiable before increasing autonomy. Her coding workflow uses an outer-loop bot to gather information and prepare a clean task, then hands that task to a coding harness (Cursor Cloud Agent) for implementation. Her `pstack` plugin packages engineering workflows and checks for coding agents.

The broader Grok Bot product supports persistent named bots with a cloud computer, tools/connectors, skills, schedules or event triggers, and bot-to-bot handoffs. Public product docs describe those capabilities; they should not all be attributed to Lauren’s personal configuration. The most reliable way to reproduce the *method* is to start with one narrow bot, teach it a repeatable workflow, inspect its work, then add triggers and delegation only after the workflow behaves reliably.

## Who and what

Lauren Tan, also known as `poteto`, is identified by AI Engineer’s speaker profile as working on Grok Bot at SpaceX Super Intelligence and as a React Compiler core team member. The same profile credits her with `pstack`, a plugin that gives coding agents workflows for investigation, changes, and verification. [AI Engineer profile](https://ai.engineer/speakers/lauren-tan)

Grok Bot is described in the product’s public guide as an agent with a cloud computer (desktop, filesystem, terminal, and apps), reusable bot instructions, connectors, skills, and routines/triggers. That means it can do more than answer in chat: it can operate a computer and use logged-in services, subject to permissions and review. [Grok Bot 101](https://grok.com/guides/bot/grok-bot-101)

## How the workflow works

### 1. Persistent role-based bots

Instead of starting each task from a blank prompt, define a bot by **name, title, and description**. The description should state the input, steps, output, and approval boundary. A bot is a reusable worker identity; a chat is an instance of work with that bot. Product docs describe chat, scheduled/event-triggered routines, and bot-to-bot messages as the main interaction modes. [Grok Bot 101](https://grok.com/guides/bot/grok-bot-101)

### 2. Outer loop and inner loop for software work

Lauren’s described coding arrangement separates context work from code work. The outer-loop agent reads sources such as Slack, Notion, GitHub, and docs, then prepares a clean prompt. A Cursor Cloud Agent is the inner-loop executor that edits and verifies code. The outer bot is not described as directly writing the code in this workflow; the coding harness owns that task. [Grok Bot 101, “Writing code with Grok Bot”](https://grok.com/guides/bot/grok-bot-101)

```mermaid
flowchart LR
  H[Human request] --> O[Outer-loop bot]
  S[Slack / Notion / GitHub / docs] --> O
  O --> C{Clarify and prepare task}
  C -->|approval or clean handoff| I[Cursor Cloud Agent]
  P[pstack skills / project rules] --> I
  I --> V[Build, tests, runtime/UI verification]
  V --> R[PR, screenshots, evidence]
  R --> H
```

This split reduces context contamination: the research agent can collect and summarize a lot of material, while the executor receives a focused request with relevant constraints. Treat the diagram as a conceptual reconstruction of the public description, not an official internal system diagram.

### 3. Skills encode repeatable work

Tan’s `pstack` is a set of coding-agent workflows and principles. Its public plugin listing describes `poteto-mode` as choosing a playbook suited to a task, with workflows for activities such as investigation, architecture, feature work, debugging, and verification. Her publicly described quality approach is to turn recurring agent errors into deterministic checks (for example, dependency boundaries or runtime/UI checks) instead of repeatedly adding prose instructions. [AI Engineer profile](https://ai.engineer/speakers/lauren-tan) · [pstack in Cursor plugins](https://github.com/cursor/plugins/tree/main) (locate the `pstack` directory)

### 4. Trust grows from observation to automation

The practical sequence is: do or supervise a workflow; correct misses; capture the reliable procedure as a skill/check; then add a schedule or event trigger. Keep a human approval gate for actions with external consequences. Grok Bot’s guide documents a separate action reviewer, allow/block rules, and escalation, while warning that bots on a shared computer may reach sites logged into by another bot. [Grok Bot 101](https://grok.com/guides/bot/grok-bot-101)

```mermaid
flowchart TD
  A[Manual task with bot] --> B[Review output and tool actions]
  B --> C{Repeatable and correct?}
  C -->|No| D[Correct prompt, tools, data, or checks]
  D --> A
  C -->|Yes| E[Save as skill / workflow]
  E --> F[Add narrow trigger]
  F --> G[Monitor runs and failures]
  G -->|Failure or scope change| D
  G -->|Stable with evidence| H[Consider more autonomy]
```

## Architecture model

The following is a useful deployment model assembled from the public capabilities. It distinguishes product components from user-controlled integrations.

```mermaid
flowchart TB
  subgraph Client[User interfaces]
    Chat[Bot chat / group chat]
    Slack[Slack, where enabled]
    Remote[Cloud desktop view]
  end
  subgraph Agent[Agent runtime]
    Router[Bot identity and instructions]
    Planner[Task planning / skill selection]
    Memory[Conversation and bot context]
    Scheduler[Schedules and event triggers]
    Reviewer[Action policy / review gate]
  end
  subgraph Tools[Execution and integrations]
    Computer[Isolated cloud computer: desktop, filesystem, terminal]
    Connectors[Connectors: email, calendar, drive, chat, GitHub, etc.]
    Skills[Skills / MCP servers / plugins]
    Coding[Cursor project or cloud coding agent]
  end
  subgraph Data[External systems and artifacts]
    SaaS[Work apps and repositories]
    Artifacts[Drafts, reports, screenshots, PRs]
    Logs[Run history / review evidence]
  end
  Chat --> Router
  Slack --> Router
  Remote --> Computer
  Router --> Planner
  Memory <--> Planner
  Scheduler --> Planner
  Planner --> Reviewer
  Reviewer --> Computer
  Reviewer --> Connectors
  Reviewer --> Skills
  Planner --> Coding
  Computer <--> SaaS
  Connectors <--> SaaS
  Skills --> Computer
  Coding --> Artifacts
  Computer --> Artifacts
  Reviewer --> Logs
```

**Boundary to keep in mind:** the public documentation explains user-visible capabilities, not the vendor’s full private backend architecture. Do not assume the exact model routing, database design, memory implementation, or isolation internals beyond what the product docs state.

## How to set up a similar system

### Option A: Reproduce the method with Grok Bot

1. **Create one primary bot.** Start with a narrow, recurring task (for example, “summarize new support feedback into a daily digest”) rather than a general multi-agent staff.
2. **Describe the workflow precisely.** Include where it looks, what it should ignore, the output format, what counts as done, and when it must ask you. Grok Bot’s guide lists name, title, and description as the core bot settings and suggests describing the workflow or demonstrating it. [Grok Bot 101](https://grok.com/guides/bot/grok-bot-101)
3. **Connect only required services.** Add the smallest set of connectors, skills, and accounts needed. Remember that a shared computer can expose logged-in sites across bots according to the guide; keep sensitive accounts and permissions in mind.
4. **Use a dry-run period.** Ask for findings and drafts only. Review sources and actions. Record failures as concrete rules or deterministic checks.
5. **Save stable procedures as skills.** Teach the bot a task, then ask it to preserve the repeatable steps in a reusable skill if the product supports this in your account.
6. **Add one trigger.** Only after manual runs are reliable, add a schedule or a specific event trigger (such as a new message in a designated channel).
7. **Gate side effects.** Require approval before sending messages, posting publicly, deleting data, spending money, changing production systems, or merging code. Set allow/block rules and review the action policy.
8. **Add specialists only when justified.** Create separate bots for distinct tools/data or genuinely different jobs. Use a chief-of-staff/router bot only when there is enough traffic to make delegation useful.

Example starter description:

> **Name:** Feedback Triage  
> **Title:** Daily support-feedback scout  
> **Description:** Each weekday, review only the designated support-feedback source. Group duplicate reports, identify likely regressions, and produce a table with issue, evidence links, impact, confidence, and suggested next step. Do not contact customers, create tickets, change code, or close issues. If evidence is missing, say what is missing. Ask me before creating or modifying anything.

### Option B: Coding-agent equivalent without Grok Bot

Use any agent platform with persistent instructions, tool access, and a coding harness. Install/use `pstack` from the official Cursor plugins repository if you work in Cursor. The core method does not depend on Grok Bot: keep an outer research/triage context, hand off a scoped task to a coding agent, and require project-specific verification evidence. [Official Cursor plugins repository](https://github.com/cursor/plugins)

Suggested handoff contract:

```text
Goal:
Relevant files / evidence:
Constraints and non-goals:
Reproduction or acceptance criteria:
Allowed tools and actions:
Must not do without approval:
Verification required:
Return: concise change summary, checks run, evidence, unresolved risks.
```

For this workspace specifically, the existing `rag-knowledge-assistant` and `llm-evaluation` projects already have retrieval, evaluation, and quality-gate examples that could become the inner-loop verification layer. Keep credentials out of prompts; use scoped environment credentials and repository-level checks.

## Team patterns and diagrams

### Small personal team

```mermaid
flowchart LR
  U[You] <--> C[Chief of Staff / intake bot]
  C --> R[Research specialist]
  C --> E[Engineering specialist]
  C --> A[Admin / scheduling specialist]
  R --> C
  E --> C
  A --> C
  C --> U
```

Use one entry point to capture intent and route work. Specialists should have narrow responsibilities and explicit tool boundaries. Human approval remains at the point of consequential action.

### Software factory loop

```mermaid
flowchart LR
  T[Issue, feedback, or alert] --> Q[Triage and reproduction]
  Q -->|well-scoped| Agent[Coding agent in isolated branch/worktree]
  Agent --> Checks[Lint, tests, type checks, architecture rules]
  Checks --> UI[Runtime/UI verification where relevant]
  UI --> Review[Human or independent review]
  Review -->|pass| PR[PR / merge under policy]
  Review -->|fail| Agent
  Checks -->|fail| Agent
  PR --> Learn[Turn repeated failures into checks / skills]
  Learn --> Agent
```

Tan’s talk/profile emphasizes reliable foundations—architecture, lint, tests, runtime verification, and formal methods for suitable invariants—before scaling the number of agents. The reported PR/revert metrics vary in secondary coverage and cannot be independently established from a single public profile; treat them as claims, not a guaranteed outcome. [AI Engineer talk/profile](https://ai.engineer/speakers/lauren-tan)

## Practical design rules

- **Start with a workflow, not an agent count.** A small number of well-scoped bots is easier to supervise.
- **Keep broad research out of the executor context.** Pass a concise brief with source links and acceptance criteria.
- **Give the agent the same feedback signals you use.** For coding, that means reproducible cases and project checks, not only natural-language instructions.
- **Turn corrections into checks.** Repeated mistakes should become lint, tests, architecture constraints, evals, or skills.
- **Use least privilege and separate accounts where possible.** A logged-in cloud computer can act with the account’s authority.
- **Require approval for external side effects.** Drafting is cheap to automate; sending, deleting, purchasing, merging, or publishing deserves a boundary.
- **Measure quality and rework, not raw output volume.** Track completion rate, error rate, time saved, approval edits, and rollback/revert rate.
- **Keep a run log.** Capture the input, sources, tool actions, result, checks, and human corrections so the workflow can improve.

## What is confirmed versus inferred

| Statement | Evidence status |
|---|---|
| Tan works on Grok Bot and created pstack | Directly stated by AI Engineer’s speaker profile |
| Her coding setup uses an outer-loop bot to collect context and a Cursor Cloud Agent for implementation | Directly stated in the Grok Bot 101 guide, in a section describing her workflow |
| Grok Bot supports cloud computer, connectors, skills, routines/triggers, and bot handoffs | Product guide capability descriptions |
| A chief-of-staff plus specialists is the right architecture for every user | Not established; presented here only as an optional scaling pattern |
| Exact internal services, model routing, and storage design | Not public in these sources; diagram is a conceptual user-level model |
| High monthly PR throughput or a low revert rate is reproducible by copying the setup | Not established; metrics are context-dependent and not independently audited here |

## Sources

1. [Grok Bot 101](https://grok.com/guides/bot/grok-bot-101) — product guide with bot configuration, tools, triggers, permissions, chains, and the outer/inner coding workflow.
2. [Lauren Tan — AI Engineer profile](https://ai.engineer/speakers/lauren-tan) — professional background, pstack, and public engineering practices.
3. [All Code Is Slop (Except Mine) — Lauren Tan, AI Engineer](https://www.youtube.com/watch?v=O_zcc6Xl12g) — talk about agent-generated code quality and verification foundations.
4. [Cursor plugins repository](https://github.com/cursor/plugins) — official home for public Cursor plugins, including pstack.
5. [Grok for Slack](https://slack.hooks.x.ai/) — current public description of the Slack integration; useful if team chat is a desired interface, but it is not required for the personal bot architecture.
6. [Why AI Agents Are Turning Into Bots — Lauren Tan & Matt Palmer](https://www.youtube.com/watch?v=wyM8cSv85hk) — interview on persistent bots, Slack, skills, meetings, and agent workflows.

