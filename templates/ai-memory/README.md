# `.ai/` Project Memory Starter

This template provides plain Markdown files for shared project memory under `.ai/`. Keeping plans, decisions, tasks, and review evidence in `.ai/` prevents context loss and stops agents from duplicating or overwriting each other's work.

## How to Copy into a New Project

Copy the `.ai/` folder (`templates/ai-memory/.ai/`) directly into the root of your target project:

```text
<your-project>/
└── .ai/
    ├── prd.md
    ├── architecture.md
    ├── decisions.md
    ├── tasks.md
    ├── review-report.md
    ├── design-system.md   (optional: UI projects)
    ├── api-contract.md    (optional: API projects)
    └── known-issues.md    (optional: deferred issues)
```

## File Purpose, Status & Single Ownership

Each `.ai/` file has **one** canonical owner to prevent concurrent edits. Other agents may read these files, but updates must be routed through `orchestrator-pm` to the owning agent:

| File | Usage | Canonical Owner | Purpose |
| --- | --- | --- | --- |
| `prd.md` | **Mandatory** | `product-analyst` | Problem, MVP scope, user stories, acceptance criteria, and Gate 1 approval. |
| `architecture.md` | **Mandatory** | `software-architect` | Tech stack, cost tiers, folder structure, data flow, security, and Gate 2 approval. |
| `decisions.md` | **Mandatory** | `software-architect` *(exclusive)* | Log of technical decisions, alternatives considered, and approval status. |
| `tasks.md` | **Mandatory** | `orchestrator-pm` *(exclusive)* | Active task board, owners, status, dependencies, and blockers. |
| `review-report.md` | **Mandatory** | `quality-security-reviewer` | Independent code/test/security review with observed evidence for Gate 3. |
| `design-system.md` | **Optional** | `ui-ux-designer` | User flows, wireframes, colors/typography, responsive rules, and UI states (UI projects). |
| `api-contract.md` | **Optional** | `backend-dev` | Endpoints, request/response examples, validation, and error codes (API projects). |
| `known-issues.md` | **Optional** | `orchestrator-pm` | Tracks deferred bugs or known limitations reported during development/review. |

*(Note: In OpenCode's strict read-only configuration, `quality-security-reviewer` returns its review findings in its response so `orchestrator-pm` or the human user can record them in `review-report.md`.)*

## How Approval Gates Connect to `.ai/`

1. **Gate 1 (Scope & PRD):** Human approves `.ai/prd.md` before design or architecture starts.
2. **Gate 2 (Design, Architecture & Cost):** Human approves `.ai/design-system.md` (if used) and `.ai/architecture.md` before coding starts.
3. **Gate 3 (Pre-Deployment / Push):** Human reviews a passing `.ai/review-report.md` before approving `git push` or deployment.
