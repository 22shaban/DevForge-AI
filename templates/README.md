# DevForge-AI Templates

Reusable, zero-cost, beginner-friendly starter templates that help you start new software projects cleanly with DevForge-AI.

Once copied into your own project folder, these templates work **independently** of the `DevForge-AI` repository.

## Available & Planned Templates

| Template | Status | Purpose |
| --- | --- | --- |
| `templates/ai-memory/` | **Available** | Shared `.ai/` project memory and planning starter files. |
| `templates/static-web/` | *Planned (Stage B)* | Minimal HTML5, CSS3, and vanilla JS static site starter. |
| `templates/local-app/` | *Planned (Stage C)* | Lightweight local frontend + backend + SQLite starter. |

## How to Choose & Copy a Template

1. **Every new project** starts with the `.ai/` memory starter:
   Copy `templates/ai-memory/.ai/` into the root of your new project folder (so `<your-project>/.ai/` exists).
2. **If you are building a static website or full-stack local app:**
   Once Stage B (`static-web/`) and Stage C (`local-app/`) are added, copy your chosen starter into `<your-project>/` alongside `.ai/`.

## Connecting a Project to Antigravity or OpenCode

After copying `.ai/` into your project root, connect your preferred AI coding environment:

- **Google Antigravity:** Copy `AGENTS.md`, `core/`, `agents/`, and `.agents/` (`agents.json`, `rules/`, `skills/`) from `DevForge-AI` into your project root (see `adapters/antigravity/README.md`).
- **OpenCode (V2):** Copy `AGENTS.md`, `core/`, `agents/`, `.agents/skills/`, `adapters/opencode/opencode.json`, and `adapters/opencode/.opencode/` into your project root (see `adapters/opencode/README.md`).

Both environments share the exact same `.ai/` memory files, three human approval gates, and zero-cost defaults.
