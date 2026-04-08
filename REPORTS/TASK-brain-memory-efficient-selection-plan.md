# Task Plan

## Title
Brain update for memory-efficient selection design

## Planned Changes
1. Update `MEMORY/invariants.md` with a rule that large option universes must not be eagerly loaded on initial render when search-first or paginated discovery can satisfy the UX.
2. Update `MEMORY/behavior-anchors.md` with the store-onboarding selector redesign as a concrete anchor.
3. Update `MEMORY/architecture-direction.md` to prefer selected-state separation plus incremental discovery for large admin/authoring selection surfaces.
4. Update `MEMORY/change-log.md` and `TASK.md` to record the governed brain-update task.

## Constraints
- This is a brain-only task; no sibling application code changes are required.
- The new rule should guide future design choices without inventing backend obligations where existing paginated/filterable contracts already suffice.
