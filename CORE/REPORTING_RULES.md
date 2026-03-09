# Reporting Rules

Persist reports for non-trivial tasks in `REPORTS/`.

## Naming Convention
- `TASK-{issue-title}-analysis.md`
- `TASK-{issue-title}-plan.md`
- `TASK-{issue-title}-implementation.md`
- `TASK-{issue-title}-verification.md`
- `TASK-{issue-title}-cleanup.md`

Use lowercase kebab-case for `{issue-title}` and keep names stable across all reports for the same task.

## Required Sections
- Problem statement
- Confirmed facts
- Assumptions
- Root cause analysis
- Affected modules
- Solution strategy
- Side effects
- Verification steps

## Rules
- Reports belong in `REPORTS/` only.
- Reports may reference `INDEX/`, `MAP/`, `MEMORY/`, and sibling repositories; they should not duplicate authoritative invariants or history.
- If a task evolves scope, append a dated addendum or create a new report with the same issue title plus a clear suffix.
