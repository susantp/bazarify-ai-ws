# Governance

This governance layer extends the existing repository brain in place. It does not replace the current memory system.

## Core Rules
- Agents must analyze before implementing.
- Non-trivial tasks require persisted reports in `REPORTS/`.
- Architecture invariants in `MEMORY/invariants.md` must be respected before, during, and after changes.
- Agents must evaluate side effects across repositories, contracts, auth boundaries, and operational runbooks before changing anything structural.
- Cleanup must occur before completion. Temporary artifacts, stale notes, and superseded task scratch files must not be left behind.
- Architecture updates require corresponding documentation updates when behavior, contracts, ownership, or operating assumptions change.
- Existing historical memory under `MEMORY/behavioral-inconsistencies/` is immutable. Evolve history by addendum or new versioned report, never destructive rewrite.
- Distilled knowledge under `MEMORY/distilled/` summarizes repeated findings and must always reference its source reports; it is a navigation aid, not a replacement for historical evidence.

## Workspace Scope
- This repository is the governance and memory workspace for the Bazarify ecosystem.
- Sibling repositories contain the application code and runtime surfaces.
- Governance decisions here must be informed by current sibling repository structure, entry points, and build/test systems.

## Source Of Truth Hierarchy
1. `GOVERNANCE.md`
2. Active task reports in `REPORTS/`
3. `MEMORY/invariants.md`
4. `MEMORY/change-log.md`
5. `MEMORY/distilled/`
6. `MAP/behavior-map.md`
7. `MEMORY/runbooks/`
8. Other memory notes in `MEMORY/`
9. Code comments
10. Session memory

## Integration Rule
- When a new governance document would duplicate an existing invariant, anchor, runbook, or incident record, reference the existing file instead of restating it.
