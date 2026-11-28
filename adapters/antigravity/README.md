# Google Antigravity Adapter

This adapter connects **DevForge-AI** to **Google Antigravity** while keeping `core/`, `.agents/skills/`, and `agents/` completely platform-independent and unchanged.

## Official Documentation

- Customization Discovery & Manifests: https://antigravity.google/docs/customization-discovery
- Subagents & Tool Allowlists: https://antigravity.google/docs/subagents
- Agent Skills: https://antigravity.google/docs/skills

## How Antigravity Discovers DevForge-AI

1. **Core Rules (`.agents/rules/devforge-core.md`):**
   Uses `trigger: always_on` and Antigravity's `@[label](path)` file-include syntax to load all four `core/*.md` files (~8 KB total, well within Antigravity's 24 KB per-file rule cap).
2. **8 Specialist Agents (`.agents/agents.json`):**
   Registers the root `agents/` directory via `{ "entries": [{ "path": "agents" }] }` without copying or duplicating `agents/*.md`. Because `mainAgent` and `subagent` default to `true`, every agent works both as a selectable primary agent (`agy --agent <name>` or `/agents`) and as a delegated subagent.
3. **12 Reusable Skills (`.agents/skills/*/SKILL.md`):**
   Natively discovered by Antigravity using progressive disclosure (metadata at startup, full `SKILL.md` loaded on activation).
4. **Shared Entry Point (`AGENTS.md`):**
   Provides workspace-level orientation for both Antigravity and other compatible tools.

## Installation & Usage

No extra installation or dependencies are required when working inside this repository—Antigravity automatically discovers `AGENTS.md`, `.agents/rules/`, `.agents/agents.json`, and `.agents/skills/`.

To use DevForge-AI in another project:
1. Copy `AGENTS.md`, `core/`, `agents/`, and `.agents/` (`agents.json`, `rules/`, `skills/`) into the target project root.
2. Start with `orchestrator-pm` (default `mainAgent: true`), which delegates to specialists or falls back to standalone sequential mode if subagent delegation is unavailable.
3. All three approval gates (PRD, Design/Architecture/Cost, Pre-Deployment) and zero-cost defaults (`model: inherit`—no paid models hardcoded) remain enforced.

## Security Limitation: `quality-security-reviewer` Tool Access

Antigravity enforces hard read-only restrictions **only** via the `tools:` allowlist array in an agent's YAML frontmatter (omitting `write_file`, `patch_file`, or `edit_file`). Prompt instructions alone do **not** prevent tool execution.

- **Current Limitation:** Because `agents/quality-security-reviewer.md` is platform-independent and has no Antigravity-specific `tools:` frontmatter, loading it directly via `.agents/agents.json` grants default tool access.
- **Recommended Hardening (Optional Thin Wrapper):** If strict tool-level read-only enforcement is required in Antigravity, add an `"exclude": ["quality-security-reviewer"]` entry to `.agents/agents.json` and create a thin Antigravity wrapper at `.agents/agents/quality-security-reviewer.md` with:
  - `tools:` allowlisting only `view_file`, `grep_search`, `find_by_name`, `run_command` (for running tests), and `send_message` (omitting all file-editing tools).
  - Body instructing it to read and follow `agents/quality-security-reviewer.md` and `core/`.

## Verification

Run these checks from the repository root in PowerShell:

1. **Validate `.agents/agents.json` JSON syntax:**
   ```powershell
   Get-Content .agents/agents.json -Raw | ConvertFrom-Json
   ```
2. **Confirm all 8 agents and 12 skills are present:**
   ```powershell
   (Get-ChildItem agents -Filter *.md).Count; (Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count
   ```
   Expected output: `8` and `12`.
3. **Confirm rule frontmatter & include targets exist:**
   ```powershell
   Get-Content .agents/rules/devforge-core.md
   ```

### Observed vs. Unverified Runtime Notes

- **Observed:** `.agents/agents.json` JSON syntax, 8 `agents/*.md` files, 12 `.agents/skills/*/SKILL.md` files, and `.agents/rules/devforge-core.md` (with 4 explicit `@[label](path)` includes) were verified on disk, and Antigravity session discovery of those rules, agents, and skills was observed in this workspace.
- **Unverified:** Independent runtime tool-enforcement testing (such as confirming tool-blocking behavior in a separate test run) has not been executed.

### Observed Read-Only Subagent Fallback (Phase 8.2)

- **VERIFIED (Phase 8.2 test environment):** Manifest-loaded custom subagents (loaded from `agents/*.md` via `.agents/agents.json`) had read-only and messaging tools only in the tested environment. Consequently, `backend-dev` and `frontend-dev` subagents could not edit files or execute shell commands there.
- **Fallback Behavior:** `orchestrator-pm` used the documented sequential/standalone fallback to complete implementation and run verification commands, while `quality-security-reviewer` remained read-only as a subagent and independently inspected files and supplied verification evidence.
- **Preserved Guardrails:** When using this fallback, `orchestrator-pm` must still preserve single file ownership, all three human approval gates, post-edit verification requirements, and strict reviewer read-only boundaries.
- **Scope Note:** This is an observed environment-specific limitation in the Phase 8.2 test configuration, **not** a universal Antigravity restriction across all versions or configurations.
