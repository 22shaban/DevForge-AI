# OpenCode Adapter

This adapter connects **DevForge-AI** to **OpenCode (V2)** while keeping `core/`, `.agents/skills/`, and `agents/` completely platform-independent and unchanged.

## Official Documentation

- Agents (V2): https://opencode.ai/docs/agents/
- Permissions (V2): https://opencode.ai/docs/permissions/
- Configuration: https://opencode.ai/docs/config/
- Instructions: https://opencode.ai/docs/instructions
- Skills: https://opencode.ai/docs/skills/

## How the Adapter Works

1. **Core Rules (`opencode.json`):**
   Uses OpenCode's native `"instructions"` array to load `AGENTS.md` and all four `core/*.md` files relative to the project root, plus global V2 `permissions` protecting `.env*` files and requiring approval for `git push`.
2. **8 Specialist Wrappers (`.opencode/agents/*.md`):**
   - `orchestrator-pm.md` uses `mode: primary` (main session agent, supports standalone fallback when subagent delegation is unavailable).
   - The 7 specialists use `mode: subagent` so they do not clutter the primary agent picker and only load into isolated child sessions when delegated or `@mention`ed.
   - All wrappers omit `model` so they inherit your active free/local model.
   - Because OpenCode does not have a native agent-file `include` directive, each wrapper uses a thin prompt instruction to read and follow its canonical file under `agents/`.
3. **12 Reusable Skills (`.agents/skills/*/SKILL.md`):**
   Natively discovered by OpenCode at the project root using progressive disclosure.
4. **Strict Read-Only Reviewer (`quality-security-reviewer.md`):**
   Starts with a default-deny `*` rule, explicitly allows only `read`, `glob`, `grep`, and `skill`, and explicitly denies `edit`, `subagent`, `execute`, `websearch`, `webfetch`, and `shell` (no shell exceptions). It returns findings in its response rather than writing files.

## Installation into a Target Project

Prerequisite: Use an OpenCode version that supports V2 agent permissions (the permissions array).

OpenCode discovers `opencode.json` and `.opencode/agents/` at the **project root**. To install DevForge-AI into a project:

1. Copy `AGENTS.md`, `core/`, `agents/`, and `.agents/skills/` into your target project root.
2. Copy `adapters/opencode/opencode.json` and `adapters/opencode/.opencode/` into your target project root.
3. Confirm your target project root contains:
   - `opencode.json`
   - `AGENTS.md`
   - `core/`
   - `agents/`
   - `.agents/skills/`
   - `.opencode/agents/`

## Verification

### Static Checks (Before Running OpenCode)

1. **Validate `opencode.json` JSON syntax:**
   ```powershell
   Get-Content opencode.json -Raw | ConvertFrom-Json
   ```
2. **Confirm all 8 wrappers and 12 skills exist:**
   ```powershell
   (Get-ChildItem .opencode/agents -Filter *.md).Count; (Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count
   ```
   Expected output: `8` and `12`.

### Runtime Verification (In OpenCode)

Static checks do **not** verify OpenCode runtime behavior. After copying into a project root and starting `opencode`:
1. Confirm `orchestrator-pm` is available as a primary agent (`Tab`).
2. Confirm specialists are discoverable via `@` mention (e.g., `@quality-security-reviewer`).
3. Verify `quality-security-reviewer` cannot edit files or run shell commands in your installed OpenCode version.

### Observed Checks (OpenCode v2.4.1 Temporary Test)

Tested in a temporary project copy without invoking an LLM or modifying `D:\Projects\DevForge-AI`:
- **Observed:** `opencode debug config` successfully parsed `opencode.json` and its 5 `instructions` entries.
- **Observed:** `opencode debug agents` discovered all 8 agents (`orchestrator-pm` as `primary`, 7 specialists as `subagent`) and parsed their V2 `permissions` (including `quality-security-reviewer` strict read-only rules).
- **Observed:** All 5 instruction files existed in the temporary root, and all 12 `.agents/skills/*/SKILL.md` files passed static directory and frontmatter compatibility checks.
- **Limitation:** OpenCode `v2.4.1` provides no non-LLM `debug` command to list loaded skills.
- **Untested:** Live skill loading inside a model session and actual agent/tool execution remain unverified.

### Observed Skill Discovery Behavior (Phase 8.2, OpenCode `v2.4.1`)

- **VERIFIED (Phase 8.2 test environment):** `.agents/skills/` remains the canonical skill location—do **not** duplicate skills into another directory.
- **Hidden-Directory `Glob` Caveat:** In the Phase 8.2 OpenCode `v2.4.1` runtime test, OpenCode's `Glob` skipped `.agents/` by default because it is a dot-directory unless `hidden: true` was specified.
- **Reliable Discovery Methods:**
  - Use the available `skill` tool when appropriate.
  - Read a known skill's `SKILL.md` directly (for example, `.agents/skills/<skill-name>/SKILL.md`).
  - Pass `hidden: true` to `Glob` when searching for skills by pattern under `.agents/`.
- **Scope Note:** This behavior was observed in the Phase 8.2 OpenCode `v2.4.1` test environment and is not a guarantee for every OpenCode version or configuration.
