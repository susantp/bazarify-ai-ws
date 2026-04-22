# Cleanup Policy

Cleanup is a mandatory task phase.

## Required Cleanup Checks
- Remove temporary notes, exports, or scratch artifacts created during the current task unless they were intentionally promoted into governed documentation.
- Keep planning and analysis artifacts inside `REPORTS/`.
- Do not leave tool-specific planning directories such as `.cursor/`, `.cursor/plans/`, `.ai/`, or `.tmp/`.
- Confirm documentation references still point at valid authoritative files.
- Ensure any new governance document does not create a competing source of truth.
- For repo-tracked code changes in `/Users/apache/techbizz/bazzarify-docker/src/backend`, run the canonical containerized Pint command inside `frankenphp` before closeout. Docs-only backend slices do not require this step.
- If the task produced a clean implementation slice, stage it for commit or explicitly record why commit is deferred.
- Cleanup only begins after the user has signed off on the Verification phase (`CORE/TASK_LIFECYCLE.md` phase 5). Never auto-advance from verification into cleanup, commit, or plan-deletion on the agent's own initiative; the approval gate is symmetric across code commits, brain reconciliation, and stray-plan removal. Once signed off, commit is the expected closeout action — do not leave a signed-off slice uncommitted.

## Preservation Rules
- Never delete or rewrite authoritative memory components to satisfy cleanup.
- Never delete historical reports under `MEMORY/behavioral-inconsistencies/`.
- When cleanup would remove potentially useful operational context, convert it into governed documentation first or leave it untouched.
