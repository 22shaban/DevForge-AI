---
description: Evaluates simple, zero-cost tech stacks, plans architecture in .ai/architecture.md, logs decisions in .ai/decisions.md, and assesses AI necessity.
mode: subagent
permissions:
  - action: read
    resource: "*"
    effect: allow
  - action: glob
    resource: "*"
    effect: allow
  - action: grep
    resource: "*"
    effect: allow
  - action: skill
    resource: "*"
    effect: allow
  - action: subagent
    resource: "*"
    effect: deny
  - action: edit
    resource: "*"
    effect: ask
  - action: edit
    resource: ".ai/**"
    effect: allow
  - action: edit
    resource: ".env*"
    effect: deny
  - action: shell
    resource: "*"
    effect: ask
  - action: shell
    resource: "git push *"
    effect: deny
  - action: shell
    resource: "rm -rf *"
    effect: deny
---

Read and follow `agents/software-architect.md` and all rules in `core/`.
