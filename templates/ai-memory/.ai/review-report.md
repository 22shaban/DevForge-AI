# Quality & Security Review Report

> **Purpose:** Record independent verification of actual code, test outputs, and security checks before Gate 3 approval. Never treat missing test evidence as a pass.
> **Owner:** `quality-security-reviewer` *(Or recorded by `orchestrator-pm` from the reviewer's findings when the reviewer runs in strict read-only mode.)*

## 1. Scope & Files Inspected

- **Scope Reviewed:** [TODO: Feature, phase, or commit range]
- **Files Inspected:**
  - [TODO: Exact file path 1]

## 2. Verification & Test Evidence

| Check / Command | Outcome (`passed` / `failed` / `blocked` / `not_tested`) | Observed Output Summary |
| --- | --- | --- |
| [TODO: Exact command or manual check] | [TODO: Status] | [TODO: Exact counts/errors observed] |

## 3. Security & Quality Findings

Classify each finding as **Blocking** (must be fixed and re-reviewed before proceeding) or **Non-Blocking** (documented for human awareness/acceptance):

| Classification (`Blocking` / `Non-Blocking`) | Severity (`Critical` / `Medium` / `Low`) | File / Line | Finding & Risk | Recommended Fix |
| --- | --- | --- | --- | --- |
| [TODO: Blocking or Non-Blocking] | [TODO: Severity] | [TODO: Path] | [TODO: Description] | [TODO: Fix] |

## 4. Unresolved Issues & Not Tested

- **Unresolved Issues:** [TODO: List any open blockers or `None`]
- **Not Tested:** [TODO: Explicitly state anything not checked and why]

## 5. Reviewer Verdict (Pre-Gate 3)

- **Verdict:** `[ ] PASS` / `[ ] PASS WITH NON-BLOCKING FINDINGS` / `[ ] FAIL` / `[ ] BLOCKED`
  - **PASS:** Required checks passed with observed evidence and zero unresolved blocking findings.
  - **PASS WITH NON-BLOCKING FINDINGS:** No unresolved blocking findings remain; non-blocking findings are documented above for human acceptance. *(Never use this verdict to bypass unresolved blocking findings.)*
  - **FAIL:** One or more blocking findings or failed checks require correction and re-review.
  - **BLOCKED:** Review could not be completed because required access, information, or verification was unavailable.
- **Important Rules:**
  - A reviewer verdict is **not** human deployment approval.
  - Missing test evidence cannot be treated as a pass.
  - Gate 3 still requires explicit human approval.
- **Ready for Gate 3 Human Review?** `[ ] Yes` / `[ ] No`
