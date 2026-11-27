# DevForge AI

**DevForge AI** is a reusable, zero-cost-first AI software development ecosystem designed to help individuals and students build software cleanly, safely, and predictably with AI assistance.

## Purpose and Goals

- **Zero-Cost First:** Prioritize open-source tools, local models, and genuinely free tiers so anyone can build software without paid subscriptions or surprise bills.
- **Beginner-Friendly:** Make technical decisions, workflows, and verification steps transparent and easy to follow for an IT student or solo builder.
- **Platform-Independent Core:** Keep rules, workflows, and skills portable across AI coding environments, with thin platform adapters where needed.
- **Disciplined Engineering:** Prevent overengineering, unsafe file edits, and unverified claims through clear operating rules and human approval checkpoints.

## Planned Architecture

DevForge AI is organized into modular layers so each part can be reused across projects:

```text
DevForge-AI/
├── README.md                  # Project overview, architecture, and vision
├── core/                      # Universal, platform-independent rules and workflows
│   ├── operating-rules.md     # Safety, approval, and anti-overengineering rules
│   ├── beginner-protocol.md   # Clear explanations and student-friendly guidance
│   ├── zero-cost-policy.md    # Strict no-spend defaults and free-tool preference
│   └── workflow.md            # Lifecycle, collaboration, checkpoints, and handoffs
├── agents/                    # (Planned) 8 specialized AI agent definitions
├── skills/                    # (Planned) Reusable Skills Library
├── adapters/                  # (Planned) Platform adapters (Google Antigravity, OpenCode)
└── templates/                 # (Planned) Reusable project starter templates
```

## Long-Term Vision

Over time, DevForge AI will grow through structured phases into a complete development toolkit containing:

1. **Universal Core Rules (`core/`):** Shared principles that every agent follows regardless of platform. *(Current Phase 1)*
2. **8 Specialized AI Agents (`agents/`):** Role-focused agents covering planning, architecture, implementation, review, testing, documentation, and maintenance.
3. **Reusable Skills Library (`skills/`):** Portable, task-specific instruction modules that agents can load on demand.
4. **Platform Adapters (`adapters/`):** Lightweight mappings for **Google Antigravity** and **OpenCode** so the same ecosystem works across tools.
5. **Reusable Project Templates (`templates/`):** Clean starter structures for common project types.

## Current Status

- **Phase 1 (Complete):** Core foundation and documentation (`README.md` and `core/`).
- **Next Phases:** Agent definitions, Skills Library, platform adapters, and project templates will be added incrementally with human approval.
