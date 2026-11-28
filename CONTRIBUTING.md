# Contributing to DevForge-AI

Thank you for helping improve **DevForge-AI**! This guide is written so students, beginners, and experienced developers can contribute safely.

## Core Contribution Rules

1. **Zero-Cost First:** Keep contributions free and local-first. Never introduce paid APIs, credit-card-required services, or unnecessary dependencies.
2. **No Secrets:** Never commit API keys, passwords, tokens, `.env` files, or personal credentials.
3. **Respect Architecture & Ownership:** Keep `core/`, `agents/`, and `.agents/skills/` platform-independent; put tool-specific integration logic inside `adapters/`.
4. **No Generated Artifacts:** Do not commit `__pycache__/`, `.pyc`, local SQLite `.db` files, or `.venv/` folders unless explicitly required.

## Step-by-Step Contribution Workflow

1. **Fork & Clone:**
   Fork the repository on GitHub, then clone your fork locally:
   ```powershell
   git clone https://github.com/YOUR-USERNAME/DevForge-AI.git
   cd DevForge-AI
   ```
2. **Create a Feature Branch:**
   ```powershell
   git checkout -b feat/your-short-topic
   ```
3. **Understand the Structure:**
   - `core/` — Universal rules (`operating-rules.md`, `beginner-protocol.md`, `zero-cost-policy.md`, `workflow.md`).
   - `agents/` — 8 canonical specialist agent definitions.
   - `.agents/skills/` — 12 reusable `SKILL.md` playbooks.
   - `adapters/` — Thin platform integrations (`antigravity/` and `opencode/`).
   - `templates/` — Starter templates (`ai-memory/`, `static-web/`, `local-app/`).
4. **Test Your Changes:**
   Run relevant local checks before opening a pull request (for example, JSON syntax checks and the `templates/local-app/` test suite):
   ```powershell
   Get-Content .agents/agents.json -Raw | ConvertFrom-Json
   Get-Content adapters/opencode/opencode.json -Raw | ConvertFrom-Json
   python -m unittest discover -s templates/local-app/tests -v
   git diff --check
   ```
5. **Open a Clear Pull Request:**
   - Keep changes focused on one topic.
   - Explain *what* changed, *why* it helps, and list the exact commands you ran to verify it.
   - Follow the review rules in `agents/quality-security-reviewer.md`: report only directly observed test outputs.
