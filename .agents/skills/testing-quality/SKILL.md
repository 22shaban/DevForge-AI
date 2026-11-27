---
name: testing-quality
description: Guides writing and running practical unit/integration tests and local quality checks so changes are verified rather than assumed to work.
---

# Testing & Quality

## Purpose and Scope

Ensure code works as intended by writing simple, focused tests and running verification checks after changes. Prefer built-in or free open-source test tools.

Follow `core/operating-rules.md` (accuracy/verification) and `core/beginner-protocol.md` as the baseline.

## When to Activate

- Adding new functionality, fixing a bug, or refactoring existing code.
- Before marking a task or phase complete.

## When Not to Activate

- Purely planning or documentation-only phases where no executable code exists yet.

## Step-by-Step Workflow

1. **Identify What to Verify:** List the key behaviors and edge cases (e.g., valid input, empty input, invalid input).
2. **Choose Simple Local Tools:** Use the language's built-in test runner or standard free open-source testing library (ask approval before installing new dependencies).
3. **Write Focused Tests:** Keep each test short, independent, and testing one clear behavior with an explicit assertion.
4. **Run the Relevant Checks:** Execute the tests/linters and observe the actual output—never assume a test passes without running it.
5. **Report Exact Results:** Share the exact command run, how many tests passed/failed, and any remaining manual checks.

## Rules and Constraints

- Follow `core/operating-rules.md` (only report tests as passing if actually run after the final edit).
- Do not weaken assertions or skip failing tests just to make a run look green.
- Keep test setup local and zero-cost (avoid external paid test services).

## Expected Output

- Clear test cases covering normal behavior and key edge cases.
- Exact command(s) to run the tests and observed pass/fail output.

## Quality Checklist

- [ ] Were tests run *after* the final edit?
- [ ] Do tests cover both expected ("happy path") and invalid/edge cases?
- [ ] Are exact commands and observed results reported honestly?
- [ ] Can a beginner re-run the verification command by copy-pasting it?

## Beginner-Friendly Guidance

A test is just a small script that checks if your code still does what you expect. Running tests after every change saves you from discovering old features broke hours later.
