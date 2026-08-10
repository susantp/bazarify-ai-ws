# Digestion Protocol

Extract durable knowledge from `REPORTS/` into the brain, then archive superseded raw trails.

Mode template: `TEMPLATES/DIGEST.md`.

## When To Digest

- User says `digest` or assigns DIGEST mode
- A distilled note would supersede a completed task set
- Reconciliation shows knowledge trapped only in REPORTS

## Phase Rules

1. **Select** report set(s) — prefer recent, high-signal, or user-named.
2. **Extract** durable facts only (invariants, patterns, runbook steps, mistakes). Do not copy narration.
3. **Write once** to the authorship home:
   - Binding obligation → `CORE/DIRECTIVES.md` (one-liner)
   - Invariant detail → `KNOWLEDGE/INVARIANTS.md`
   - Domain summary → `KNOWLEDGE/distilled/<topic>.md` (must cite source reports)
   - Mistake → `MEMORY/DO_NOT_REPEAT.md`
   - Ops triage → `RUNBOOKS/<topic>.md`
4. **Link** from indexes / route maps if navigation changed.
5. **Queue archive** per `REPORTS/README.md` (collapse to `REPORTS/archive/`); do not bulk-archive unless the task explicitly includes it.
6. **Log** in `MEMORY/change-log.md`.

## Non-Goals

- Do not rewrite `MEMORY/behavioral-inconsistencies/`
- Do not invent sibling paths
- Do not treat distilled notes as evidence replacement for source reports until archival completes
