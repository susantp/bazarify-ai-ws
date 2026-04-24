# Lifecycle

All non-trivial work follows seven governed phases. This document is the merged authority for the task lifecycle, plan policy, reporting format, and cleanup policy; workflow variants (feature, bug fix, refactor, incident) specialize the same seven phases and appear under `Variants` below.

Source of truth hierarchy for conflicts: `GOVERNANCE.md` -> `Source Of Truth Hierarchy`.

## 1. Issue Intake
- Capture the active task in `TASK.md`.
- Identify repositories, modules, and memory records in scope.
- Check `MEMORY/.memory-baseline` and `last_commit.txt` for drift context.

## 2. Analysis
- Read relevant entries from `INDEX/`, `MEMORY/`, and `MAP/` before proposing changes.
- Confirm facts from the sibling application repositories when the task touches runtime behavior, contracts, or architecture.
- Record confirmed facts and open assumptions in `REPORTS/` when persisted reporting is required.

## 3. Planning

### Planning Requirements
- Plans are grounded in inspected repository facts, not assumptions.
- Plans identify repositories in scope across the Bazarify ecosystem.
- Plans identify affected modules, contract / auth / persistence boundaries, side effects, relevant runbooks, verification strategy, and documentation impact.
- Plans justify why the proposed approach is the simplest durable solution, not just the first possible fix.
- Plans call out explicitly when an abstraction is necessary versus when a direct change is better.
- Plans call out when framework / library / platform documentation needs to be checked because correctness depends on current upstream behavior.
- Plans define how success will be verified.
- Plans are persisted to `REPORTS/` for non-trivial tasks.
- Plans explicitly decide whether the work is a single clean slice or should be chunked; large or high-risk work defaults to chunked execution.
- Structural or architectural work requires explicit architecture validation against `CORE/ARCHITECTURE_CHECKLIST.md` before implementation.

### Prohibitions
- Do not keep authoritative task plans only in ephemeral session memory.
- Do not create alternate planning systems outside `REPORTS/`.

## 4. Implementation
- Apply the smallest change set that satisfies the plan.
- Preserve existing authorities and avoid creating parallel systems.
- Keep implementation aligned with `MEMORY/invariants.md` and mapped ownership boundaries.

## 5. Verification
- Run the relevant checks for the affected repositories.
- Verify behavior, contracts, and side effects, not just file diffs.
- Persist verification findings in `REPORTS/` for non-trivial tasks.
- Present the outcome to the user (touched files, test/type-check results, smoke results, residual risk) and wait for explicit go-ahead before any Cleanup, Commit, or Documentation Update work. The lifecycle pauses here by default; the agent does not self-advance.

## Verification Gate

Once Verification completes, the agent presents:
1. Touched files + one-line intent each.
2. Verification outcomes (tests, type-checks, smokes).
3. Residual risk or follow-up.
4. Stop.

The agent MUST NOT commit code, reconcile brain (`AGENTS.md`, `MEMORY/invariants.md`, `MEMORY/change-log.md`, `MEMORY/skills/**`, `MAP/**`, `INDEX/**`), delete stray plan files (`~/.cursor/plans/**`, `REPORTS/**`), or advance any TODO to `commit: done` until the user gives an explicit same-session affirmative ("commit", "ship it", "go ahead", "do the cleanup", or equivalent). Silence, thanks-only replies, topic pivots, or clarifying follow-up questions do not count.

Trivial closeouts (one-character typo, comment-only edit) may skip the gate. Introducing a new file, invariant, dependency, cross-repo change, or any edit to the brain always requires the gate.

Symmetric enforcement: code commits, brain reconciliation, and stray-plan cleanup all wait behind the same sign-off; the agent must not ship the ungated class first while holding the gated class.

## 6. Cleanup

Cleanup is a mandatory phase and begins only after explicit Verification sign-off. Do not pre-stage cleanup or commit work in parallel while waiting.

### Required Cleanup Checks
- Remove temporary notes, exports, or scratch artifacts created during the task unless promoted into governed documentation.
- Keep planning and analysis artifacts inside `REPORTS/` only.
- Do not leave tool-specific planning directories (`.cursor/`, `.cursor/plans/`, `.ai/`, `.tmp/`).
- Confirm documentation references still point at valid authoritative files.
- Ensure any new governance document does not create a competing source of truth (see `GOVERNANCE.md` -> `Source Of Truth Hierarchy`).
- For repo-tracked code changes in the `backend` sibling (`GOVERNANCE.md` -> `Sibling Repository Layout`), run the canonical containerized Pint command inside `frankenphp` before closeout: `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp vendor/bin/pint --dirty --format agent`. Docs-only backend slices do not require this step.
- Run the Session Residue audit (`MEMORY/skills/residue-cleanup/SKILL.md`) before closeout.
- If the task produced a clean implementation slice, stage it for commit or explicitly record why commit is deferred. Once the user signs off, commit is the expected closeout action — do not leave a signed-off slice uncommitted.
- For chunked work, cleanup and commit happen per chunk when possible rather than waiting for the whole program of work.
- Commit messages describe the real behavioral or architectural change, not just file activity.

### Preservation Rules
- Never delete or rewrite authoritative memory components to satisfy cleanup.
- Never delete historical reports under `MEMORY/behavioral-inconsistencies/`.
- When cleanup would remove potentially useful operational context, convert it into governed documentation first or leave it untouched.

## 7. Documentation Update
- Update documentation whenever architecture, workflow, or operational expectations changed.
- Prefer appending to the established memory model over rewriting history.
- Architecture validation is required before structural changes and reflected in final task documentation.
- When the task changes governed code or memory and the repository state is cleanly sliceable, close the lifecycle with a meaningful commit so git history reflects system evolution.

## Reports

Persist reports for non-trivial tasks in `REPORTS/` only.

### Naming Convention
- `TASK-{issue-title}-analysis.md`
- `TASK-{issue-title}-plan.md`
- `TASK-{issue-title}-implementation.md`
- `TASK-{issue-title}-verification.md`
- `TASK-{issue-title}-cleanup.md`

Use lowercase kebab-case for `{issue-title}` and keep names stable across all reports for the same task.

### Required Sections
- Problem statement
- Confirmed facts
- Assumptions
- Root cause analysis
- Affected modules
- Solution strategy
- Side effects
- Verification steps

### Rules
- Reports belong in `REPORTS/` only.
- Reports may reference `INDEX/`, `MAP/`, `MEMORY/`, and sibling repositories; they do not duplicate authoritative invariants or history.
- If a task evolves scope, append a dated addendum or create a new report with the same issue title plus a clear suffix.

### Retention
See `REPORTS/README.md` for active-vs-archive retention policy.

## Chunking
- If work grows beyond one cleanly verifiable change set, prefer chunked execution.
- Chunk boundaries follow real behavioral / architectural / verification boundaries, not file counts.
- Each chunk runs its own seven-phase lifecycle.

## Variants

Feature / Bug Fix / Refactor / Incident all follow phases 1-7; specialization is focus and evidence gathering.

### Feature
- Identify which repository owns the behavior and which repositories consume the contract.
- Validate the feature against `MEMORY/invariants.md` and `MAP/behavior-map.md`.
- Check architecture impact before adding routes, models, contracts, or modules.
- Verify build, test, and contract behavior in affected repositories.
- Update memory and runbooks when the feature changes operational behavior.

### Bug Fix
- Read relevant invariants, anchors, map entries, and prior incident reports under `MEMORY/behavioral-inconsistencies/`.
- Reproduce or confirm from current repository facts.
- Identify the canonical ownership boundary for the fix.
- Implement the smallest correction that preserves existing contracts.
- Verify fix + side effects across affected repositories.

### Refactor
- Confirm the target behavior is already understood from current memory and code anchors.
- Preserve behavior first; structural cleanup is not permission to change contracts.
- Run the architecture checklist before moving ownership, boundaries, or module structure.
- Verify behavior equivalence, side effects, and runbook validity.
- Update documentation only where maintainability or operating guidance changed.

### Incident
- Capture incident scope and impacted repositories.
- Gather evidence from current code, memory, logs, and recent change context.
- Persist analysis in `REPORTS/` and preserve long-term incident history under `MEMORY/behavioral-inconsistencies/` when appropriate.
- Identify root cause, blast radius, and containment strategy.
- Verify whether invariants were violated or missing.
- Document remediation, verification, and follow-up guardrails.
- Update runbooks, invariants, or anchors when the incident reveals a durable operating rule.
