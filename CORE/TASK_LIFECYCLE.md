# TASK LIFECYCLE

Every non-trivial task follows these 7 phases. Do not skip phases.

Conflict hierarchy: `CORE/SOURCE_OF_TRUTH.md`. Binding rules: `CORE/DIRECTIVES.md`.

---

## Task Modes

Classify before executing. Load matching template from `TEMPLATES/`.

- `ANALYZE_ONLY` — inspect only, produce findings (read-only audits may skip ACTIVE_CONTEXT / REPORTS; see template)
- `PLAN_ONLY` — produce plan, no implementation
- `APPLY` — implement the change
- `CLOSE_TASK` — full cleanup, reconciliation, commit (after Verification Gate), disclosure
- `DIGEST` — extract knowledge from reports, archive (`CORE/DIGESTION_PROTOCOL.md`)

---

## Phase 1 — Issue Intake

- Understand scope. Re-read the request.
- Load mandatory kernel (`AGENTS.md` → `CORE/DIRECTIVES.md` → this file → `CORE/CONTEXT_ROUTER.md`).
- Classify mode and route; load matching `TEMPLATES/` + route map.
- Capture/update `MEMORY/ACTIVE_CONTEXT.md` unless mode is a read-only audit (`TEMPLATES/ANALYZE_ONLY.md` → Read-only audit exception).
- Check route-relevant `MEMORY/DO_NOT_REPEAT.md` entries.
- Check `MEMORY/.memory-baseline` for drift context.
- Check `MEMORY/behavioral-inconsistencies/` when incident-shaped.

---

## Phase 2 — Analysis

- Read route-mapped files only; expand with evidence.
- Confirm facts from sibling repositories when touching runtime behavior, contracts, or architecture.
- For structural changes: run `CORE/ARCHITECTURE_CHECKLIST.md`.
- Record confirmed facts and open assumptions in `REPORTS/` when persisted reporting is required.

---

## Phase 3 — Planning

- Define solution approach; prefer smallest durable change.
- Persist plan to `REPORTS/` for non-trivial tasks.
- Identify repos in scope, modules, contract/auth/persistence boundaries, side effects, runbooks, verification strategy, documentation impact.
- Decide single clean slice vs chunked execution (large/high-risk defaults to chunked).
- Do not keep authoritative plans only in session memory.
- Do not create alternate planning systems outside `REPORTS/`.

---

## Phase 4 — Implementation

- Apply the smallest change set that satisfies the plan.
- Preserve existing authorities; avoid parallel systems.
- Keep aligned with `KNOWLEDGE/INVARIANTS.md` and mapped ownership.
- Apply proactive skills from `CORE/CONTEXT_ROUTER.md`.

---

## Phase 5 — Verification

- Run relevant checks for affected repositories.
- Verify behavior, contracts, and side effects — not just diffs.
- For API or UI edits, run the producer/consumer contract-parity audit and the React identity-key audit before declaring verification complete.
- Persist verification findings in `REPORTS/` for non-trivial tasks.
- Present outcomes and **stop** (Verification Gate).

### Verification Gate

Once Verification completes, present:

1. Touched files + one-line intent each
2. Verification outcomes (tests, type-checks, smokes)
3. Residual risk or follow-up
4. Stop

MUST NOT commit code, reconcile brain, delete stray plan files, or advance cleanup until the user gives an explicit same-session affirmative ("commit", "ship it", "go ahead", "do the cleanup", or equivalent). Silence, thanks-only, or topic pivots do not count.

Trivial closeouts (one-character typo, comment-only) may skip the gate. New files, invariants, dependencies, cross-repo changes, or any brain edit always require the gate.

Symmetric: code commits, brain reconciliation, and stray-plan cleanup all wait behind the same sign-off.

---

## Phase 6 — Cleanup

Begins only after Verification sign-off.

- Remove temporary notes/scratch unless promoted into governed documentation.
- Keep planning/analysis inside `REPORTS/` only.
- Do not leave `.cursor/`, `.cursor/plans/`, `.ai/`, `.tmp/`.
- Confirm documentation references still point at authoritative files.
- Backend code slices: run containerized Pint (see `CORE/DIRECTIVES.md` / `CORE/ROUTE_MAP_BACKEND.md`).
- Run `SKILLS/residue-cleanup/SKILL.md` before closeout.
- Stage commit or record why deferred; signed-off slices should commit.

### Preservation

- Never delete/rewrite authoritative memory to satisfy cleanup.
- Never delete `MEMORY/behavioral-inconsistencies/`.

---

## Phase 7 — Documentation Updates

- Update docs when architecture, workflow, or operating expectations changed.
- Prefer append/evolve over rewriting history.
- New mistake → `MEMORY/DO_NOT_REPEAT.md`.
- Durable learning → `KNOWLEDGE/` or distilled per `CORE/DIGESTION_PROTOCOL.md`.
- Update `MEMORY/ACTIVE_CONTEXT.md` (current state only).
- Update `MEMORY/change-log.md` for durable brain/system evolution.
- Confirm `git status` and disclose in final response.

---

## Reports

Persist in `REPORTS/` only.

### Naming

- `TASK-{issue-title}-analysis.md`
- `TASK-{issue-title}-plan.md`
- `TASK-{issue-title}-implementation.md`
- `TASK-{issue-title}-verification.md`
- `TASK-{issue-title}-cleanup.md`

Lowercase kebab-case `{issue-title}`; stable across the task set.

### Required Sections

Problem statement, Confirmed facts, Assumptions, Root cause analysis, Affected modules, Solution strategy, Side effects, Verification steps.

### Retention

See `REPORTS/README.md`.

---

## Chunking

- Prefer chunked execution when work exceeds one cleanly verifiable change set.
- Chunk on behavioral/architectural/verification boundaries.
- Each chunk runs its own seven-phase lifecycle.

---

## Variants

Feature / Bug Fix / Refactor / Incident all follow phases 1–7.

### Feature

- Identify owning repository and contract consumers.
- Validate against `KNOWLEDGE/INVARIANTS.md` and `MAP/behavior-map.md`.
- Architecture impact before new routes/models/contracts/modules.

### Bug Fix

- Read invariants, map, `DO_NOT_REPEAT`, and prior incidents.
- Confirm from current repository facts.
- Smallest correction that preserves contracts.

### Refactor

- Preserve behavior; checklist before ownership/module moves.
- Verify equivalence and runbook validity.

### Incident

- Persist analysis in `REPORTS/`; long-term history under `MEMORY/behavioral-inconsistencies/` when appropriate.
- Update runbooks/invariants/DO_NOT_REPEAT when a durable rule emerges.
