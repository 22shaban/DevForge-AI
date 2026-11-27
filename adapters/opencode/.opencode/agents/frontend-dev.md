---
description: Implements responsive, accessible user interfaces following approved .ai/design-system.md, .ai/architecture.md, and .ai/api-contract.md.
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
    resource: "git push --force *"
    effect: deny
  - action: shell
    resource: "rm -rf *"
    effect: deny
---

Read and follow `agents/frontend-dev.md` and all rules in `core/`.
