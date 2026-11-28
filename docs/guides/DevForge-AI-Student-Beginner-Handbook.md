# DevForge-AI — Official Student & Beginner Handbook

**A Practical, Zero-Cost-First Guide to Building Software Safely with AI Agents**

- **Version / Milestone:** Local milestone `7356d13` (`feat: harden local app template and agent workflows`)
- **Supported Environments:** Google Antigravity and OpenCode (V2)
- **Target Audience:** College students, beginners, and self-taught developers
- **Repository:** `D:\Projects\DevForge-AI` (local)

> **Important Repository Note:** The current local milestone `7356d13` (`feat: harden local app template and agent workflows`) is **local-only** and has not yet been pushed to GitHub (`origin/main` is one commit behind). If you download or clone from GitHub before the latest local changes are published, you may receive an earlier version of the repository.

---

## Table of Contents

1. [Chapter 1 — Introduction to DevForge-AI](#chapter-1--introduction-to-devforge-ai)
2. [Chapter 2 — Requirements and Prerequisites](#chapter-2--requirements-and-prerequisites)
3. [Chapter 3 — Downloading and Installing DevForge-AI](#chapter-3--downloading-and-installing-devforge-ai)
4. [Chapter 4 — Understanding the DevForge-AI Folder Structure](#chapter-4--understanding-the-devforge-ai-folder-structure)
5. [Chapter 5 — Complete Antigravity Installation and Setup](#chapter-5--complete-antigravity-installation-and-setup)
6. [Chapter 6 — Complete OpenCode Installation and Setup](#chapter-6--complete-opencode-installation-and-setup)
7. [Chapter 7 — Your First Project Using DevForge-AI](#chapter-7--your-first-project-using-devforge-ai)
8. [Chapter 8 — Understanding Agents and Skills](#chapter-8--understanding-agents-and-skills)
9. [Chapter 9 — Using DevForge-AI Starter Templates](#chapter-9--using-devforge-ai-starter-templates)
10. [Chapter 10 — Testing, Debugging and Quality Review](#chapter-10--testing-debugging-and-quality-review)
11. [Chapter 11 — Git and Repository Safety](#chapter-11--git-and-repository-safety)
12. [Chapter 12 — Zero-Cost Usage and Limitations](#chapter-12--zero-cost-usage-and-limitations)
13. [Chapter 13 — Student Learning and Practice Roadmap](#chapter-13--student-learning-and-practice-roadmap)
14. [Chapter 14 — Quick Reference and Glossary](#chapter-14--quick-reference-and-glossary)
15. [Chapter 15 — Switching Between Antigravity and OpenCode](#chapter-15--switching-between-antigravity-and-opencode)

---

## Chapter 1 — Introduction to DevForge-AI

### What Is DevForge-AI?

**DevForge-AI** is a reusable, zero-cost-first, beginner-friendly AI software development ecosystem. Instead of giving an AI assistant one vague prompt and hoping it writes an entire app without breaking things, DevForge-AI gives you a structured set of plain-text rules, specialist roles (agents), reusable checklists (skills), starter templates, and shared project memory files.

Everything in DevForge-AI is stored as standard Markdown and JSON files inside your project folder. That means you own your setup, you can read every rule in plain English, and you are never locked into a single paid tool or proprietary vendor.

### Why Was It Created? And What Problems Does It Solve?

When students and beginners use ordinary AI chat tools to build software, four common problems happen:

1. **Surprise Costs & Credit-Card Traps:** AI assistants often suggest paid APIs, cloud databases, or "free trials" that require a credit card. DevForge-AI enforces a strict **zero-cost-first** policy.
2. **Scope Creep & Broken Code:** Asking an AI to "build my app" in one shot often produces bloated code, missing error handling, and unverified claims that "everything works."
3. **Context Loss:** Long AI chats forget earlier decisions. DevForge-AI stores decisions, requirements, and task lists in a `.ai/` folder inside your project so nothing is lost.
4. **Tool Lock-In:** Switching between AI coding tools usually means rewriting prompts from scratch. DevForge-AI separates its **shared core** from thin **platform adapters** so you can use **Google Antigravity** or **OpenCode** on the exact same project.

### Who Should Use DevForge-AI?

- **College and IT students** building coursework, capstones, or portfolio projects on standard laptops.
- **Beginners and self-taught developers** who want plain-English explanations and copy-pasteable verification commands.
- **Solo builders** who want predictable, testable software without paid subscriptions.

### How Does It Differ from Ordinary AI Coding Conversations?

| Aspect | Ordinary AI Chat | DevForge-AI |
| :--- | :--- | :--- |
| **Structure** | Unstructured back-and-forth prompts | Guided lifecycle with clear roles |
| **Cost Protection** | May suggest paid services by default | Strict Tier 1–4 cost check; blocks paid options without approval |
| **Memory** | Buried in chat history | Saved in `.ai/` Markdown files (`prd.md`, `tasks.md`, etc.) |
| **Verification** | Often claims code works without running it | Requires observed command output and independent review |
| **Human Control** | AI may edit or run commands unexpectedly | Three mandatory **Human Approval Gates** |

### Core Concepts in Plain English

- **AI Coding Agent:** An AI assistant configured with a specific job description, boundaries, and instructions (for example, a database developer or a security reviewer).
- **Multi-Agent Development:** Splitting a software project across focused specialists—just like a real software team—where each specialist owns specific files and does not overwrite another's work.
- **How Everything Works Together:**
  - **`core/` rules** set universal safety, beginner-explanation, zero-cost, and workflow laws.
  - **`agents/`** define *who* does each job (8 canonical specialists).
  - **`.agents/skills/`** provide *how-to* playbooks (12 reusable skills loaded on demand).
  - **`adapters/`** connect those shared files to **Google Antigravity** or **OpenCode**.
  - **`templates/`** give you ready-to-copy project starters (`ai-memory`, `static-web`, `local-app`).

### Architecture & End-to-End Workflow

```text
+-----------------------------------------------------------------------+
|                        DEVFORGE-AI SHARED CORE                        |
|  AGENTS.md  |  core/ (4 rules)  |  agents/ (8)  |  .agents/skills/ (12)|
+-----------------------------------+-----------------------------------+
                                    |
          +-------------------------+-------------------------+
          v                                                   v
+--------------------+                             +--------------------+
| Antigravity Adapter|                             |  OpenCode Adapter  |
| .agents/agents.json|                             | opencode.json      |
| .agents/rules/     |                             | .opencode/agents/  |
+--------------------+                             +--------------------+
```

Every project built with DevForge-AI follows a predictable seven-stage flow with **three human approval gates**:

```text
1. Planning (.ai/prd.md)
       │
       ▼  [GATE 1: Human approves Scope & PRD]
2. Architecture & Design (.ai/design-system.md + .ai/architecture.md)
       │
       ▼  [GATE 2: Human approves Design, Stack & Zero-Cost Plan]
3. Development (frontend-dev / backend-dev + .ai/tasks.md)
       │
       ▼
4. Testing (Automated unit tests & syntax/UI checks)
       │
       ▼
5. Review (quality-security-reviewer inspects code + observed test output)
       │
       ▼  [GATE 3: Human approves Review Report before git push / deploy]
6. Approval & 7. Delivery (Clean Git commit, local run, or approved free host)
```

---

## Chapter 2 — Requirements and Prerequisites

DevForge-AI is designed to run comfortably on standard student hardware without paid subscriptions.

### Supported Operating Systems & Tested Environments

- **Primary Tested OS:** Windows 10 and Windows 11 (using **PowerShell**).
- **Platform Compatibility:** Because DevForge-AI consists of Markdown, JSON, Python 3 standard library templates, and standard HTML/CSS/JS, the framework files also work on macOS and Linux, though all copy-paste commands in this handbook are written and verified for **Windows PowerShell**.

### Mandatory vs. Optional Tools

| Tool | Status | Purpose | Cost |
| :--- | :--- | :--- | :--- |
| **Windows 10 / 11 + PowerShell** | **Mandatory** | Operating system and command-line shell | Included with Windows |
| **Git** | **Mandatory** | Downloading updates, tracking changes, safe commits | Free & Open-Source |
| **Antigravity OR OpenCode** | **Mandatory (pick at least one)** | AI coding environment that runs the agents | Free options available |
| **AI Model / Provider** | **Mandatory** | Powers the AI agents (hosted free tier or local) | Free-tier quotas available |
| **Python 3 (e.g., 3.11+)** | **Recommended / Optional** | Required for `templates/local-app/` and local HTTP preview | Free & Open-Source |
| **Modern Web Browser** | **Mandatory** | Previewing web apps and using DevTools (`F12`) | Free (Edge, Chrome, Firefox) |
| **Ollama (Local Models)** | **Optional** | Running AI models locally on your own GPU/CPU | Free & Open-Source |

> **Zero-Cost Note:** Paid AI subscriptions are **never** mandatory to use DevForge-AI. Hosted free tiers have usage limits (quotas), and local models depend on your hardware, which Chapter 12 explains in detail.

### PowerShell Basics for Beginners

PowerShell is the built-in Windows command-line terminal. To open it:
1. Press `Win + S`, type `PowerShell`, and press `Enter`.
2. Common commands you will use throughout this handbook:
   - `pwd` — Shows your current folder path.
   - `cd D:\Projects` — Moves into a folder.
   - `ls` (or `Get-ChildItem`) — Lists files in the current folder.
   - `Ctrl + C` — Stops a running local server or command.

### Checking What Is Already Installed

Run these commands in PowerShell to check your system before installing anything:

```powershell
# 1. Check PowerShell version
$PSVersionTable.PSVersion

# 2. Check if Git is installed
git --version

# 3. Check if Python 3 is installed (needed for local-app template)
python --version
```

**What success looks like:**
- `git --version` prints something like `git version 2.47.1.windows.1`.
- `python --version` prints something like `Python 3.11.9`.
- If you see `The term 'git' is not recognized...`, Git is not installed yet (see Chapter 3).

### Environment-Specific Requirements

- **Google Antigravity:** Requires an installed Antigravity client/CLI (`agy`) and an active account/provider supported by Antigravity.
- **OpenCode:** Requires OpenCode **V2** (tested with `opencode v2.4.1`) that supports the V2 `permissions` array in agent frontmatter and `opencode.json`.
- **Internet Connectivity:** Required when downloading DevForge-AI from GitHub and whenever using hosted cloud AI models. Once DevForge-AI and your code are on your computer, `templates/static-web/` and `templates/local-app/` run **100% offline** for coding and testing.
- **Optional Ollama:** Requires installing Ollama locally and having sufficient RAM/VRAM for the model you choose. Local Ollama is optional and is **not** required to use DevForge-AI.

---

## Chapter 3 — Downloading and Installing DevForge-AI

You can download DevForge-AI in two ways: **Method A (`git clone`)** or **Method B (GitHub ZIP download)**.

### Method A: Git Clone (Recommended)

Cloning with Git is recommended because it preserves version history and makes future updates easy.

**Step 1: Install Git (if not already installed)**
- Download Git for Windows from the official site: https://git-scm.com/download/win
- Run the installer using the default recommended options.
- Close and reopen PowerShell, then verify:
  ```powershell
  git --version
  ```

**Step 2: Open PowerShell and navigate to your Projects folder**
```powershell
New-Item -ItemType Directory -Force -Path "D:\Projects" | Out-Null
cd D:\Projects
```

**Step 3: Clone the DevForge-AI repository**
```powershell
git clone https://github.com/YOUR-REPO-OWNER/DevForge-AI.git
```
*(Replace the URL with the actual GitHub repository URL you are cloning from.)*

**Step 4: Enter the repository directory**
```powershell
cd D:\Projects\DevForge-AI
```

**Step 5: Verify the downloaded files**
```powershell
Get-ChildItem -Force
(Get-ChildItem agents -Filter *.md).Count
(Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count
```
**Expected output:** You should see `AGENTS.md`, `README.md`, `core`, `agents`, `.agents`, `adapters`, and `templates`, plus counts of `8` agents and `12` skills.

---

### Method B: GitHub ZIP Download (No Git Required Initially)

If you cannot install Git yet, you can download a ZIP archive from GitHub:

1. Open the DevForge-AI repository page on GitHub in your web browser.
2. Click the green **`<> Code`** button, then click **Download ZIP**.
3. Open your `Downloads` folder, right-click `DevForge-AI-main.zip`, and choose **Extract All...**.
4. Extract it to `D:\Projects\DevForge-AI` (make sure you don't end up with a double folder like `D:\Projects\DevForge-AI\DevForge-AI-main\`).
5. Open PowerShell, navigate to the extracted folder, and verify the structure:
   ```powershell
   cd D:\Projects\DevForge-AI
   Get-ChildItem -Force
   ```

> **Important Note on Repository Version:** The latest local milestone `7356d13` (`feat: harden local app template and agent workflows`) is currently **local-only** and has not been pushed to GitHub. Users cloning or downloading a ZIP from GitHub may receive an earlier version until those changes are published.

### Difference Between `git clone` and ZIP Download

| Feature | `git clone` | GitHub ZIP Download |
| :--- | :--- | :--- |
| **Includes `.git` history?** | Yes | No |
| **Easy updates (`git pull`)?** | Yes, one command | No, must re-download and re-extract |
| **Can track your own commits?** | Yes | Not unless you run `git init` |

### Updating Your Local Repository Safely

If you used `git clone` and want to fetch newer published updates later:

```powershell
cd D:\Projects\DevForge-AI
git status
git pull
```

- Always run `git status` first to make sure you don't have uncommitted local edits that might conflict.
- **Never** run `git push` or publish changes to a remote repository unless you have explicitly reviewed your changes and intend to publish them.

---

## Chapter 4 — Understanding the DevForge-AI Folder Structure

Understanding where each file lives prevents confusion when you switch tools or start a new project.

### Actual Directory Tree

```text
DevForge-AI/
├── AGENTS.md                          # Shared platform-independent project entry point
├── README.md                          # Project overview, architecture, and phase status
├── core/                              # Universal rules shared by all agents & platforms
│   ├── operating-rules.md             # Approval rules, safe file handling, accuracy
│   ├── beginner-protocol.md           # Plain-English explanations & step-by-step guidance
│   ├── zero-cost-policy.md            # Zero-spending default & Tier 1-4 hierarchy
│   └── workflow.md                    # 5-stage lifecycle, handoffs, .ai/tasks.md checkpoints
├── agents/                            # 8 canonical, platform-independent specialist agents
│   ├── orchestrator-pm.md
│   ├── product-analyst.md
│   ├── ui-ux-designer.md
│   ├── software-architect.md
│   ├── frontend-dev.md
│   ├── backend-dev.md
│   ├── quality-security-reviewer.md
│   └── devops-docs-engineer.md
├── .agents/                           # Antigravity manifest, always-on rules, and shared skills
│   ├── agents.json                    # Registers root agents/ for Antigravity
│   ├── rules/
│   │   └── devforge-core.md           # Antigravity always_on rule including core/*.md
│   └── skills/                        # 12 canonical, platform-independent skills (SKILL.md)
├── adapters/                          # Thin platform-specific integrations
│   ├── antigravity/
│   │   └── README.md                  # Antigravity setup & verification guide
│   └── opencode/
│       ├── opencode.json              # OpenCode V2 config (loads AGENTS.md + core/*.md)
│       ├── README.md                  # OpenCode setup & verification guide
│       └── .opencode/
│           └── agents/                # 8 thin OpenCode V2 wrappers (.md)
└── templates/                         # Reusable starter templates for new projects
    ├── README.md
    ├── ai-memory/                     # .ai/ project memory starter (8 Markdown files)
    ├── static-web/                    # HTML5/CSS3/vanilla JS static site starter
    └── local-app/                     # Python 3 stdlib + SQLite local full-stack starter
```

### Key Concepts Explained with Examples

- **Canonical Agent Definitions (`agents/*.md`):** These 8 files are the **single source of truth** for what each agent does. Whether you use Antigravity or OpenCode, `backend-dev` follows `agents/backend-dev.md`.
- **Environment-Specific Agent Wrappers (`adapters/opencode/.opencode/agents/*.md`):** OpenCode needs its own YAML header (`mode: primary` or `mode: subagent`, plus V2 `permissions`). Instead of duplicating 70 lines of instructions, each OpenCode wrapper is a tiny ~40-line file that says: *"Read and follow `agents/<name>.md` and all rules in `core/`."*
- **Shared Instructions (`AGENTS.md` and `core/*.md`):** `AGENTS.md` is the entry point, and `core/*.md` holds the four universal rulebooks.
- **Skills (`.agents/skills/<skill-name>/SKILL.md`):** Think of agents as *team members* and skills as *reference manuals*. For example, when `backend-dev` designs a table, it opens `.agents/skills/database-api/SKILL.md`.
- **Platform Adapters (`adapters/`):** Thin bridges that tell Antigravity or OpenCode how to load the shared files.
- **Starter Templates (`templates/`):** Ready-to-copy folders so you don't start a new student project from an empty directory.

---

## Chapter 5 — Complete Antigravity Installation and Setup

### 1. What Is Antigravity?

**Google Antigravity** is an agentic AI coding environment (IDE and CLI `agy`) that natively discovers workspace rules, custom agents via `.agents/agents.json`, and skills via `.agents/skills/`.

### 2. How to Obtain and Install Antigravity

Install Google Antigravity using its official documentation and installer:
- Official Antigravity documentation: https://antigravity.google/docs/
- Customization Discovery & Manifests: https://antigravity.google/docs/customization-discovery
- Subagents & Tool Allowlists: https://antigravity.google/docs/subagents
- Agent Skills: https://antigravity.google/docs/skills

After installing, confirm the CLI is available (if using the CLI) or launch the Antigravity IDE.

### 3. Opening DevForge-AI as a Workspace

1. Open Antigravity.
2. Choose **Open Folder** (or **Open Workspace**) and select `D:\Projects\DevForge-AI` (or your own project folder where you copied the DevForge-AI files).
3. No extra installation or npm/pip dependencies are required for DevForge-AI itself.

### 4–7. How Discovery Works Automatically

When you open the workspace, Antigravity discovers four pieces automatically:
1. **Workspace Instructions (`AGENTS.md`):** Loaded as the project entry point.
2. **Always-On Core Rules (`.agents/rules/devforge-core.md`):** Uses `trigger: always_on` and Antigravity's `@[label](path)` syntax to include all four `core/*.md` files (~8 KB total, within Antigravity's 24 KB per-file rule cap).
3. **Custom Agents (`.agents/agents.json`):** Contains `{ "entries": [{ "path": "agents" }] }`. This registers all 8 files in `agents/` without duplicating them. Because `mainAgent` and `subagent` default to `true`, every agent works both as a selectable primary agent (`agy --agent <name>` or `/agents`) and as a delegated subagent.
4. **Skills (`.agents/skills/*/SKILL.md`):** Discovered natively using progressive disclosure (Antigravity sees each skill's `name` and `description` at startup and reads the full `SKILL.md` only when needed).

### 8–12. Using the Orchestrator and Building a Project

1. **Select `orchestrator-pm`:** Start a conversation with `orchestrator-pm` (or use `AGENTS.md` in the default workspace).
2. **Start a new project task:**
   > *"I want to build a Study Task Manager web app that runs locally on Windows with zero paid services. Please start with Gate 1: ask clarifying questions and draft `.ai/prd.md`."*
3. **Review the plan (Gate 1 & Gate 2):** Read `.ai/prd.md`, `.ai/design-system.md`, and `.ai/architecture.md`. Reply with `"Approved — proceed to Gate 2"` or `"Approved — begin implementation"`.
4. **Approve implementation:** Watch `.ai/tasks.md` update as tasks move from `todo` to `in_progress` and `done`.
5. **Run tests and request review:** Ask `orchestrator-pm` to run verification commands and hand the observed output to `quality-security-reviewer` before Gate 3.

### Setup Verification Checklist (PowerShell)

Run these commands from `D:\Projects\DevForge-AI` (or your project root):

```powershell
# 1. Validate .agents/agents.json JSON syntax
Get-Content .agents/agents.json -Raw | ConvertFrom-Json

# 2. Confirm 8 agents and 12 skills exist
(Get-ChildItem agents -Filter *.md).Count
(Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count

# 3. Confirm core rule includes exist
Get-Content .agents/rules/devforge-core.md
```
**Expected output:** `entries : {@{path=agents}}`, `8`, `12`, and the rule markdown listing all four `core/*.md` includes.

### Observed Environment-Specific Limitations & Security Notes

- **Observed Phase 8.2 Subagent Limitation:** In the Phase 8.2 test environment, manifest-loaded custom subagents (loaded from `agents/*.md` via `.agents/agents.json`) had **read-only and messaging tools only**. As a result, `backend-dev` and `frontend-dev` subagents could not edit files or run shell commands there. `orchestrator-pm` automatically used its documented **standalone sequential fallback** to complete edits and run tests while `quality-security-reviewer` remained read-only.
  - *Scope Note:* This was observed in the Phase 8.2 test configuration and is **not** a universal limitation across all Antigravity versions or configurations.
- **Hardening `quality-security-reviewer` (Optional):** In Antigravity, prompt rules alone do not block tools—only a `tools:` allowlist in frontmatter does. Because `agents/quality-security-reviewer.md` is platform-independent, loading it directly grants default tool access in standard Antigravity configs. If you need strict tool-level read-only enforcement, see `adapters/antigravity/README.md` for the optional `.agents/agents/quality-security-reviewer.md` wrapper pattern.

### Common Antigravity Setup Mistakes & Fixes

| Mistake | Symptom | Fix |
| :--- | :--- | :--- |
| Opening a parent folder (`D:\Projects`) instead of `D:\Projects\DevForge-AI` | Agents and `.agents/rules/` are not discovered | Use **Open Folder** on the exact project root containing `AGENTS.md` and `.agents/` |
| Copying `agents/` without `.agents/agents.json` | Antigravity does not list the 8 specialist agents | Copy `.agents/agents.json`, `.agents/rules/`, and `.agents/skills/` too |
| Expecting `quality-security-reviewer` to be tool-blocked without a wrapper | Reviewer has default edit tools if not restricted | Use the optional wrapper described in `adapters/antigravity/README.md` |

---

## Chapter 6 — Complete OpenCode Installation and Setup

### 1. What Is OpenCode?

**OpenCode** is a terminal-based open-source AI coding agent that supports multiple models/providers and uses `opencode.json` plus `.opencode/agents/` for project configuration. DevForge-AI targets **OpenCode V2** (tested with `opencode v2.4.1`).

### 2. How to Install OpenCode

Install OpenCode using the official documentation:
- Official OpenCode Docs: https://opencode.ai/docs/
- Agents (V2): https://opencode.ai/docs/agents/
- Permissions (V2): https://opencode.ai/docs/permissions/
- Configuration: https://opencode.ai/docs/config/
- Instructions: https://opencode.ai/docs/instructions
- Skills: https://opencode.ai/docs/skills/

Verify your installed version in PowerShell:
```powershell
opencode --version
```
Make sure you use an OpenCode version that supports the V2 `permissions` array.

### 3. Opening DevForge-AI in OpenCode

OpenCode reads `opencode.json` and `.opencode/agents/` from the **project root**.
- **Inside `DevForge-AI` itself:** Notice that `opencode.json` and `.opencode/` live inside `adapters/opencode/` so they don't clutter the root repository. To run OpenCode on a project, copy the adapter files into your **target project root**:
  1. Copy `AGENTS.md`, `core/`, `agents/`, and `.agents/skills/` into your target project root.
  2. Copy `adapters/opencode/opencode.json` and `adapters/opencode/.opencode/` into your target project root.
  3. Open PowerShell in your target project root and run `opencode`.

### 4–8. How the OpenCode Adapter, Wrappers, and Skills Work

- **`opencode.json`:** Loads `AGENTS.md` and all four `core/*.md` files via `"instructions"`, allows skills, protects `.env*` files from editing (`"effect": "deny"`), allows read-only `git status *` / `git diff *`, asks before `edit`, `shell`, or `git push *`, and denies `git push --force *` and `rm -rf *`.
- **8 Thin Agent Wrappers (`.opencode/agents/*.md`):**
  - `orchestrator-pm.md` has `mode: primary` so it appears as your main session agent (`Tab` to switch).
  - The other 7 agents have `mode: subagent` so they stay out of the primary picker and run in isolated child sessions when delegated or `@mention`ed.
  - All wrappers omit `model` so they inherit whichever free or local model you currently have selected.
  - Because OpenCode has no `include` directive inside agent Markdown files, each wrapper instructs the agent to read and follow its canonical file in `agents/<name>.md`.
- **`.agents/skills/` Discovery & Caveat:** OpenCode discovers `.agents/skills/*/SKILL.md` natively.
  - **Observed Caveat (`OpenCode v2.4.1`, Phase 8.2):** OpenCode's `Glob` tool skips `.agents/` by default because it is a hidden dot-directory unless `hidden: true` is passed.
  - **Reliable Alternatives:** Use the `skill` tool, read `.agents/skills/<skill-name>/SKILL.md` directly, or pass `hidden: true` to `Glob` when supported.

### 9–12. Invoking the Orchestrator, Subagents, and Read-Only Reviewer

1. Start `opencode` in your project root and press `Tab` to select `orchestrator-pm`.
2. You can delegate naturally through `orchestrator-pm` or mention a specialist with `@` (for example, `@quality-security-reviewer`).
3. **Strict Read-Only Reviewer Boundary:** `adapters/opencode/.opencode/agents/quality-security-reviewer.md` starts with a default-deny `*` rule, allows only `read`, `glob`, `grep`, and `skill`, and explicitly denies `edit`, `subagent`, `execute`, `websearch`, `webfetch`, and `shell`. It returns findings in its reply so `orchestrator-pm` or you can save them to `.ai/review-report.md`.

### Verification Steps for OpenCode

**Static checks (PowerShell, before running OpenCode):**
```powershell
Get-Content opencode.json -Raw | ConvertFrom-Json
(Get-ChildItem .opencode/agents -Filter *.md).Count
(Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count
```
Expected output: valid JSON object, `8`, and `12`.

**CLI debug checks (verified in OpenCode `v2.4.1`):**
```powershell
opencode debug config
opencode debug agents
```
- `opencode debug config` confirms `opencode.json` and its 5 `instructions` entries load cleanly.
- `opencode debug agents` confirms all 8 agents (`orchestrator-pm` as `primary`, 7 as `subagent`) and their V2 permissions load cleanly.

### Model Quotas & Local Ollama Notes

- **Hosted Free-Model Quotas:** Free hosted models have rate limits and daily/monthly quotas. If a task is interrupted mid-way by a quota limit, `.ai/tasks.md` checkpointing lets you resume safely later (see Chapter 10).
- **Local Ollama Test Caveat:** In testing with local Ollama `llama3.1:8b`, direct inference timed out after 60 seconds and was impractical in that configuration (see Chapter 12 for exact details). Do not assume every model or provider will behave identically.

---

## Chapter 7 — Your First Project Using DevForge-AI

Let's walk through building a real beginner project—a **Study Task Manager**—using `templates/local-app/` and `templates/ai-memory/`.

### Step 1: Create a Separate Project Directory

Never build your own apps inside `D:\Projects\DevForge-AI`. Create a separate folder and copy the templates:

```powershell
# 1. Create your project folder
New-Item -ItemType Directory -Force -Path "D:\Projects\study-task-manager" | Out-Null

# 2. Copy the local-app starter (including hidden dotfiles like .gitignore and .env.example)
Get-ChildItem -Force "D:\Projects\DevForge-AI\templates\local-app" | Copy-Item -Destination "D:\Projects\study-task-manager" -Recurse -Force

# 3. Copy the .ai/ memory starter
Copy-Item "D:\Projects\DevForge-AI\templates\ai-memory\.ai" -Destination "D:\Projects\study-task-manager" -Recurse -Force
```

Now connect your chosen environment:
- **For Antigravity:**
  ```powershell
  Copy-Item "D:\Projects\DevForge-AI\AGENTS.md" -Destination "D:\Projects\study-task-manager" -Force
  Copy-Item "D:\Projects\DevForge-AI\core" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  Copy-Item "D:\Projects\DevForge-AI\agents" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  Copy-Item "D:\Projects\DevForge-AI\.agents" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  ```
- **For OpenCode:**
  ```powershell
  Copy-Item "D:\Projects\DevForge-AI\AGENTS.md" -Destination "D:\Projects\study-task-manager" -Force
  Copy-Item "D:\Projects\DevForge-AI\core" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  Copy-Item "D:\Projects\DevForge-AI\agents" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  New-Item -ItemType Directory -Force -Path "D:\Projects\study-task-manager\.agents" | Out-Null
  Copy-Item "D:\Projects\DevForge-AI\.agents\skills" -Destination "D:\Projects\study-task-manager\.agents" -Recurse -Force
  Copy-Item "D:\Projects\DevForge-AI\adapters\opencode\opencode.json" -Destination "D:\Projects\study-task-manager" -Force
  Copy-Item "D:\Projects\DevForge-AI\adapters\opencode\.opencode" -Destination "D:\Projects\study-task-manager" -Recurse -Force
  ```

### Step 2–3: Open the Project & Ask Orchestrator to Clarify Requirements

Open `D:\Projects\study-task-manager` in Antigravity or OpenCode, select `orchestrator-pm`, and paste:

> *"I want to customize this `local-app` project into a Study Task Manager for college students. Users should be able to add a study task with a subject name, view their list of tasks, and delete completed tasks. Keep it 100% local and zero-cost using Python + SQLite. Please start with Gate 1: review `.ai/prd.md` and ask any clarifying questions."*

### Step 4–5: Review the Plan, Architecture & Task Ownership

- `product-analyst` updates `.ai/prd.md` with MVP features and *Out of Scope* items (like cloud sync or user login). Reply **`Approved for Gate 1`** once you agree.
- `ui-ux-designer` updates `.ai/design-system.md` and `software-architect` updates `.ai/architecture.md` and `.ai/decisions.md`.
- `orchestrator-pm` updates `.ai/tasks.md` so every file has a single owner.

### Step 6–7: Approve Implementation & Delegate

Reply **`Approved for Gate 2 — begin implementation`**.
`orchestrator-pm` routes backend tasks (`backend/db.py`, `backend/server.py`, `.ai/api-contract.md`) to `backend-dev` and frontend tasks (`frontend/index.html`, `styles.css`, `app.js`) to `frontend-dev` (or executes sequentially in standalone fallback mode if subagent writes are unavailable).

### Step 8–10: Run Tests, Request Review & Fix Findings

Run the template's built-in checks in PowerShell:
```powershell
cd D:\Projects\study-task-manager
python -m py_compile backend/db.py backend/server.py tests/test_db.py tests/test_server.py
python -m unittest discover -s tests -v
```
Paste or ask `orchestrator-pm` to supply the exact command output to `quality-security-reviewer`. If any *Critical* or *Medium* findings are reported, ask `orchestrator-pm` to route the fix to the owning developer and re-run the tests.

### Step 11–12: Review Final Diff & Create Local Git Commit After Approval

> **Safety Rule:** Never blindly approve destructive commands (`rm -rf`, `Remove-Item -Recurse`), unreviewed commits, `git push`, deployments, or paid operations. Always inspect `git status` and `git diff` first.

```powershell
git init
git status
git diff
```
Once you have personally verified the diff and `.ai/review-report.md` passes (Gate 3), you can stage and commit locally:
```powershell
git add .
git commit -m "feat: build study task manager MVP"
```

---

## Chapter 8 — Understanding Agents and Skills

### What Are Agents, Orchestrators, Skills, and Core Rules?

- **Core Rules (`core/`):** Non-negotiable laws that apply to every agent (zero-cost policy, beginner protocol, human approval gates, safe file handling).
- **Orchestrator (`orchestrator-pm`):** The project manager who talks to you, breaks work into tasks, updates `.ai/tasks.md`, and routes work to specialists.
- **Canonical Agents (`agents/`):** The 8 specialists who each own a specific domain.
- **Skills (`.agents/skills/`):** 12 focused how-to guides (e.g., `database-api`, `security-audit`, `testing-quality`) that agents read on demand.

### The 8 Canonical Specialist Agents

| Agent ID | Purpose & Responsibilities | When to Use & Example |
| :--- | :--- | :--- |
| **`orchestrator-pm`** | Central coordinator, `.ai/tasks.md` owner, enforces Gates 1–3, standalone fallback | Always your starting point for multi-step projects. *Example:* "Plan and coordinate my Study Task Manager." |
| **`product-analyst`** | Turns ideas into testable MVP requirements and *Out of Scope* in `.ai/prd.md` | At project start (Gate 1). *Example:* "Define MVP stories for a habit tracker." |
| **`ui-ux-designer`** | Plans user flows, wireframes, states, accessibility in `.ai/design-system.md` | Before coding UI (Gate 2). *Example:* "Design mobile-first layout and error states." |
| **`software-architect`** | Selects zero-cost stacks, plans `.ai/architecture.md` & `.ai/decisions.md`, checks AI necessity | Before coding (Gate 2). *Example:* "Decide between static-web vs local-app." |
| **`frontend-dev`** | Builds responsive, accessible HTML/CSS/JS matching `.ai/design-system.md` | Implementing UI after Gate 2. *Example:* "Build the task form and list in `frontend/`." |
| **`backend-dev`** | Builds local DB schemas, validation, APIs, tests, and `.ai/api-contract.md` | Implementing API/DB after Gate 2. *Example:* "Add `POST /api/items` with SQLite." |
| **`quality-security-reviewer`** | Read-only inspector of code, tests, security, and supplied command output | Before accepting code or Gate 3. *Example:* "Audit `server.py` and verify `unittest` output." |
| **`devops-docs-engineer`** | Safe Git staging/commits, `README.md`, `.gitignore`, zero-cost deploy planning | Setup, docs, and Gate 3 prep. *Example:* "Check `.gitignore` for `.env` and draft `README.md`." |

### Why `quality-security-reviewer` Should Remain Read-Only

If the same person who wrote an exam also graded it, mistakes would slip through. Keeping `quality-security-reviewer` read-only ensures:
1. It cannot silently edit code or weaken test assertions to make failures look green.
2. It must inspect actual files and actual supplied terminal output, returning findings to `orchestrator-pm` so the owning developer fixes them properly.

### Agent Interaction & Single-Ownership Diagram

```text
                      [ Human User ]
                            │ (Approves Gates 1, 2, 3)
                            ▼
                   [ orchestrator-pm ] ◄── owns .ai/tasks.md
          ┌─────────┬───────┴───────┬─────────┐
          ▼         ▼               ▼         ▼
   product-analyst  ui-ux-designer  software-architect  devops-docs-engineer
   (.ai/prd.md)    (.ai/design-     (.ai/architecture.md (README.md, Git,
                    system.md)       .ai/decisions.md)    .gitignore)
                            │
                ┌───────────┴───────────┐
                ▼                       ▼
          frontend-dev            backend-dev
          (frontend/*)            (backend/*, .ai/api-contract.md)
                └───────────┬───────────┘
                            ▼
                quality-security-reviewer (Read-Only)
                (inspects files + observed test output)
```

---

## Chapter 9 — Using DevForge-AI Starter Templates

DevForge-AI includes three verified starter templates under `templates/`:

### 1. `templates/ai-memory/`

- **What It Is:** Eight plain Markdown files inside `.ai/` (`prd.md`, `architecture.md`, `decisions.md`, `tasks.md`, `review-report.md`, plus optional `design-system.md`, `api-contract.md`, `known-issues.md`).
- **Who Should Use It:** Every DevForge-AI project.
- **Technologies:** Pure Markdown (zero dependencies).
- **How to Copy:** `Copy-Item "D:\Projects\DevForge-AI\templates\ai-memory\.ai" -Destination "D:\Projects\my-app" -Recurse -Force`
- **Customizable:** Replace `[TODO]` placeholders through the owning agents.

### 2. `templates/static-web/`

- **What It Is:** A dependency-free static website starter.
- **Who Should Use It:** Beginners building portfolios, landing pages, or club websites that do not need a database.
- **Technologies:** Semantic HTML5 (`index.html`), mobile-first CSS3 (`styles.css` with `768px` breakpoint and system fonts), vanilla JavaScript (`app.js` with accessible nav toggle and footer year), plus `.gitignore` and `README.md`.
- **How to Copy:**
  ```powershell
  New-Item -ItemType Directory -Force -Path "D:\Projects\my-static-site" | Out-Null
  Get-ChildItem -Force "D:\Projects\DevForge-AI\templates\static-web" | Copy-Item -Destination "D:\Projects\my-static-site" -Recurse -Force
  ```
- **Run & Test Commands:**
  - Double-click `index.html`, or run `python -m http.server 8000` and open `http://127.0.0.1:8000`.
  - Check Browser DevTools (`F12`) Console for `0` errors, test `Tab` focus outlines, and test `375px` mobile menu toggle (`aria-expanded`).
- **Student Project Idea:** Personal Developer Portfolio or College Club Event Page.

### 3. `templates/local-app/`

- **What It Is:** A lightweight local full-stack starter with a persistent database.
- **Who Should Use It:** Students building apps that need to save, list, and delete data locally.
- **Technologies:** Python 3 standard library (`http.server` + `sqlite3`) in `backend/db.py` and `backend/server.py`; HTML5, CSS3, and vanilla JS (`fetch()` + safe `textContent`) in `frontend/`; `unittest` suite in `tests/test_db.py` and `tests/test_server.py`; `.env.example` and `.gitignore`.
- **Available Functionality:**
  - `GET /api/health` → `{"status": "ok"}`
  - `GET /api/items` → Lists items from SQLite (`items` table: `id`, `title`, `created_at`)
  - `POST /api/items` and `DELETE /api/items/<id>` (with parameterized queries and input validation)
  - Note: `http.server` is for **local development and learning only**, not public production hosting.
- **Run & Test Commands:**
  ```powershell
  python backend/server.py
  python -m py_compile backend/db.py backend/server.py tests/test_db.py tests/test_server.py
  python -m unittest discover -s tests -v
  ```
- **Student Project Idea:** Study Task Manager, Book Reading Log, or Local Expense Tracker.

---

## Chapter 10 — Testing, Debugging and Quality Review

### Why Testing Matters

Tests prove your code actually works after you edit it—instead of guessing.

### Running Automated Tests & Checking Syntax

For Python (`templates/local-app/`):
```powershell
python -m py_compile backend/db.py backend/server.py tests/test_db.py tests/test_server.py
python -m unittest discover -s tests -v
```
**How to read the output:** Look for `Ran X tests in 0.XXXs` followed by `OK`. If you see `FAILED (failures=1)` or `ERROR`, read the traceback line from bottom to top to find the file, line number, and error message.

For JavaScript (`templates/static-web/` or `frontend/app.js`):
- Open Browser DevTools (`F12`) → **Console** and confirm `0` errors.
- If you have Node.js installed, you can also run a quick syntax check: `node --check frontend/app.js`.

### Requesting Code Review & Handling Findings

1. Run your tests *after* your final edit and copy the exact command + output.
2. Ask `orchestrator-pm` to send the files and observed output to `quality-security-reviewer`.
3. Findings are ranked by severity:
   - **Critical:** Security flaws (e.g., exposed secrets, SQL injection), data loss, or failing tests. **Must be fixed before Gate 3.**
   - **Medium:** Missing validation, broken edge cases, or accessibility gaps. Should be fixed before release.
   - **Low:** Minor polish or code clarity improvements.
4. After fixing a finding, **re-run the tests** and supply fresh post-edit output before asking for re-review.

### Understanding Review Verdicts

| Status | Meaning |
| :--- | :--- |
| **`PASS`** | Code was inspected and observed post-edit tests passed with no blocking issues. |
| **`BLOCKED`** | Cannot proceed due to a Critical issue, failing test, missing tool, or waiting on user approval. |
| **`UNVERIFIED`** | A claim was made, but complete observed command output was not supplied. |
| **`NOT TESTED`** | The check or test was never executed. |

### Handling Interrupted Tasks with `.ai/tasks.md`

If a hosted AI model hits a free quota limit or your session stops mid-task:
1. `orchestrator-pm` marks the interrupted task as `blocked` in `.ai/tasks.md` with the reason, last completed checkpoint, files already changed, and remaining work.
2. When you return (or switch environments), ask `orchestrator-pm` to read `.ai/tasks.md`, inspect the actual files on disk, verify completed tasks, and resume from the earliest incomplete task.

---

## Chapter 11 — Git and Repository Safety

### Essential Git Terms in Plain English

- **Repository:** A project folder tracked by Git (contains a hidden `.git/` folder).
- **Working Tree:** The current files you see and edit in your folder.
- **Staging:** Picking which changed files you want to include in your next save point (`git add`).
- **Commit:** A saved snapshot of your staged changes with a message (`git commit`).
- **Branch:** An independent line of development (usually `main`).
- **Remote:** A copy of your repository hosted online, such as on GitHub (`origin`).
- **Clone / Pull / Push:** `clone` downloads a repo for the first time; `pull` downloads new commits from a remote; `push` uploads your local commits to a remote.

### Everyday Safe Git Commands (PowerShell)

```powershell
git status              # Shows modified, untracked, and staged files
git diff                # Shows exact line-by-line changes before staging
git diff --check        # Checks for trailing whitespace or merge conflict markers
git add <file>          # Stages a specific file for commit
git commit -m "message" # Creates a local commit
git log -n 5 --oneline  # Shows the last 5 commits
git pull                # Safely fetches and merges remote updates
```

### Critical Safety Rules

1. **Never blindly run AI-generated Git commands.** Commands like `git reset --hard`, `git push --force`, or `rm -rf` can permanently destroy your work.
2. **Protect Secrets:** Never commit API keys, passwords, tokens, `.env` files, or private credentials. Keep `.env` in `.gitignore` and use `.env.example` with placeholder values only.
3. **Approval Required:** Staging, committing, pushing (`git push`), deleting files, and deploying to any host always require your explicit review and approval.

---

## Chapter 12 — Zero-Cost Usage and Limitations

### The Zero-Cost-First Philosophy

DevForge-AI classifies every tool and service into four tiers:
- **Tier 1 (Default):** Completely free & open-source local tools (Python, SQLite, HTML/CSS/JS, Git).
- **Tier 2 (Acceptable with limits):** Reputable free cloud services that require **no credit card** and have clear limits.
- **Tier 3 (Blocked by default):** Time-limited or credit-limited "free trials" that expire or convert to paid plans.
- **Tier 4 (Blocked by default):** Any service requiring a credit card or upfront payment.

### Hosted Free-Model Quotas vs. Local Models

- **Hosted Free Tiers:** Easy to start on any student laptop with internet, but providers enforce rate limits and daily/monthly token quotas. If your quota runs out, pause, record state in `.ai/tasks.md`, and resume later or switch models.
- **Internet Requirements:** Needed for GitHub downloads and hosted AI models; not needed for running local Python/SQLite/static-web apps.
- **Hardware & Local Model Speed:** Running AI models locally requires substantial RAM/VRAM and can be slow on student laptops.

### Documented Local Ollama Test (`llama3.1:8b`)

During local environment testing of Ollama with `llama3.1:8b`:
- The original `llama3.1:8b` model was already installed locally.
- A temporary 8K context model alias was created successfully.
- Direct inference **timed out after 60 seconds**, and no active runner appeared in `ollama ps`.
- The temporary alias was cleaned up, leaving the original `llama3.1:8b` model intact.
- Local Ollama was therefore considered **impractical in the tested configuration**.

*Note:* This documents the observed result in that specific test configuration—it does not mean Ollama is universally incompatible or that 8K context is impossible on all RTX 3060 or similar systems.

---

## Chapter 13 — Student Learning and Practice Roadmap

Follow this progression at your own pace:

### 1. Beginner
- Install Git and check PowerShell basics.
- Download DevForge-AI and explore `README.md`, `AGENTS.md`, and `core/`.
- Read the 8 files in `agents/` and 12 skills in `.agents/skills/`.

### 2. Beginner+
- Set up either **Antigravity** (Chapter 5) or **OpenCode** (Chapter 6).
- Copy `templates/static-web/` + `templates/ai-memory/` into a new folder and build a personal portfolio.

### 3. Intermediate
- Copy `templates/local-app/` + `templates/ai-memory/` to build a full-stack local app (e.g., Study Task Manager).
- Work through Gate 1, Gate 2, and Gate 3 using `orchestrator-pm`, `backend-dev`, and `frontend-dev`.
- Run `unittest` and request an independent `quality-security-reviewer` check.

### 4. Advanced
- Create a custom skill in `.agents/skills/` for a domain you care about.
- Customize `templates/` or build an adapter for another AI coding tool.

### 5. Portfolio Level
- Build a complete zero-cost project with clean `.ai/architecture.md` and `.ai/decisions.md` documentation.
- Add comprehensive unit tests, maintain a clean GitHub repository (with no secrets), and prepare a live local demo.

### Free / Low-Cost Student Project Ideas
- **Static Web:** Personal Portfolio, Campus Club Directory, Exam Countdown & Study Links Hub.
- **Local App (Python + SQLite):** Study Task Manager, Lab Equipment Checkout Log, Flashcard Practice Tracker, Personal Budget Ledger.

---

## Chapter 14 — Quick Reference and Glossary

### Essential Commands (PowerShell)

| Task | Command |
| :--- | :--- |
| Check Git & Python | `git --version; python --version` |
| Verify Antigravity manifest | `Get-Content .agents/agents.json -Raw \| ConvertFrom-Json` |
| Verify OpenCode config | `Get-Content opencode.json -Raw \| ConvertFrom-Json` |
| Count agents & skills | `(Get-ChildItem agents -Filter *.md).Count; (Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count` |
| Run `local-app` server | `python backend/server.py` |
| Run `local-app` tests | `python -m unittest discover -s tests -v` |
| Review Git changes | `git status; git diff; git diff --check` |

### Useful Copy-Paste Prompts

- **Start a project (Gate 1):** *"Act as `orchestrator-pm`. I want to build [idea] locally at zero cost. Start Gate 1 by drafting `.ai/prd.md` and asking clarifying questions."*
- **Approve Gate 2:** *"Approved for Gate 1. Please proceed to Gate 2: create `.ai/design-system.md` and `.ai/architecture.md`."*
- **Request Review:** *"Implementation is complete. Here is the exact test command and output: [paste output]. Please ask `quality-security-reviewer` to review the code and evidence."*

### Official Documentation Links

- **Antigravity:** https://antigravity.google/docs/customization-discovery | https://antigravity.google/docs/subagents | https://antigravity.google/docs/skills
- **OpenCode:** https://opencode.ai/docs/agents/ | https://opencode.ai/docs/permissions/ | https://opencode.ai/docs/config/ | https://opencode.ai/docs/skills/
- **Git for Windows:** https://git-scm.com/download/win

### Beginner Glossary

- **Adapter:** A small bridge file that connects shared DevForge-AI rules to a specific AI tool (Antigravity or OpenCode).
- **Approval Gate:** A mandatory pause point where the human reviews and approves work before the AI moves forward.
- **Canonical Definition:** The single official source-of-truth file (for example, `agents/backend-dev.md`).
- **Frontmatter:** The `---` metadata block at the top of a Markdown file that tells tools an agent's name or permissions.
- **MVP (Minimum Viable Product):** The smallest working version of your app that solves the core problem.
- **Single Ownership:** Assigning one agent to own a file at a time so two agents never overwrite each other.
- **Skill:** A reusable `SKILL.md` checklist loaded only when an agent needs that expertise.

---

## Chapter 15 — Switching Between Antigravity and OpenCode

DevForge-AI keeps your **canonical agents, core rules, skills, project source code, and `.ai/` memory** completely shared. Only the thin adapter files differ between **Antigravity** and **OpenCode**.

```text
+-------------------+       +-------------------------------+       +-------------------+
|                   |       |  SHARED DEVFORGE-AI PROJECT   |       |                   |
| Google Antigravity| <---> |  AGENTS.md, core/, agents/,   | <---> |   OpenCode (V2)   |
| .agents/agents.json       |  .agents/skills/, .ai/, src/  |       |  opencode.json    |
| .agents/rules/    |       |                               |       |  .opencode/agents/|
+-------------------+       +-------------------------------+       +-------------------+
```

### A. Switching from Antigravity to OpenCode

1. **Understand what stays shared:** Your `AGENTS.md`, `core/`, `agents/`, `.agents/skills/`, `.ai/` memory files, and all project source files stay untouched.
2. **Install OpenCode (V2)** if not already installed (`opencode --version`).
3. **Copy OpenCode adapter files** into your project root (if not already present): `adapters/opencode/opencode.json` and `adapters/opencode/.opencode/`.
4. **Open your existing project** in PowerShell and run `opencode`.
5. **Verify `opencode.json`:** Run `Get-Content opencode.json -Raw | ConvertFrom-Json` (or `opencode debug config`) to confirm `AGENTS.md` and `core/*.md` are listed in `"instructions"`.
6. **Verify the 8 agent wrappers:** Confirm `.opencode/agents/` has all 8 `.md` files (`opencode debug agents`).
7. **Verify canonical agents & skills:** Confirm `agents/*.md` (8) and `.agents/skills/*/SKILL.md` (12) exist. Remember OpenCode's `Glob` skips `.agents/` unless `hidden: true` is used, so rely on the `skill` tool or direct file reads.
8. **Start `orchestrator-pm`** (`Tab` to select primary agent).
9. **Check `.ai/tasks.md` and project files:** Ask `orchestrator-pm` to inspect `.ai/tasks.md` and verify completed work on disk.
10. **Resume safely** from the earliest incomplete task.
- *What changes:* `quality-security-reviewer` becomes strictly read-only via V2 `permissions` and returns findings in chat rather than editing `.ai/review-report.md` directly; model selection uses your OpenCode provider.

### B. Switching from OpenCode to Antigravity

1. **Open your existing project** folder in Antigravity (**Open Folder**).
2. **Verify workspace instructions:** Confirm `AGENTS.md` and `.agents/rules/devforge-core.md` are present.
3. **Verify `.agents/agents.json`:** Ensure `.agents/agents.json` exists (`{ "entries": [{ "path": "agents" }] }`); copy it from `DevForge-AI\.agents\agents.json` and `.agents/rules/` if your project only had `.agents/skills/`.
4. **Verify agent discovery:** Run `(Get-ChildItem agents -Filter *.md).Count` (`8`) and check `/agents` in Antigravity.
5. **Verify skills discovery:** Run `(Get-ChildItem .agents/skills -Filter SKILL.md -Recurse).Count` (`12`).
6. **Check tool permissions:** Note whether your Antigravity environment gives subagents write access or uses read-only subagents with `orchestrator-pm` standalone fallback (Chapter 5), and apply the optional reviewer wrapper if strict tool-level blocking is desired.
7. **Inspect project files and `.ai/tasks.md`** before continuing.
8. **Continue the project safely** with `orchestrator-pm`.
- *What changes:* Discovery switches from `opencode.json` + `.opencode/agents/` to `.agents/rules/` + `.agents/agents.json`, and model selection uses Antigravity's configured model.

### C. Shared vs. Platform-Specific Content

| Component | Shared or Environment-Specific | Location |
| :--- | :--- | :--- |
| **`agents/`** | **Shared** canonical definitions | `agents/*.md` |
| **`core/`** | **Shared** universal rules | `core/*.md` |
| **`.agents/skills/`** | **Shared** canonical skills | `.agents/skills/*/SKILL.md` |
| **Antigravity adapter** | **Antigravity-specific** | `.agents/agents.json`, `.agents/rules/devforge-core.md`, `adapters/antigravity/` |
| **OpenCode adapter** | **OpenCode-specific** | `opencode.json`, `.opencode/agents/*.md`, `adapters/opencode/` |
| **Project source & `.ai/`** | **Shared** project files | `frontend/`, `backend/`, `tests/`, `.ai/` |
| **Environment configuration** | **Platform-specific** | Antigravity IDE/CLI settings vs. OpenCode provider/model config |

### D. Important Migration Rules & Checklist

- **Never re-clone** if your project is already on disk—just add the missing adapter files.
- **Never duplicate** `agents/*.md` or `.agents/skills/` into separate folders.
- **Never overwrite** existing `.ai/` memory or source files blindly; preserve Git history (`git status` before and after).
- **Never let two agents** (or both IDEs simultaneously) edit the same file at once.
- **Always check tool permissions** and run verification tests before resuming implementation.

**Quick Migration Checklist (Both Directions):**
- [ ] `git status` checked before switching
- [ ] Target adapter files present and valid JSON
- [ ] 8 `agents/*.md` and 12 `.agents/skills/*/SKILL.md` intact
- [ ] `.ai/tasks.md` inspected and actual files verified
- [ ] Relevant test suite (`unittest` or browser check) run before resuming work
