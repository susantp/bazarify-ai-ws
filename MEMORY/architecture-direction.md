# Architecture Direction

This note records the current preferred engineering direction for the Bazarify ecosystem.

## Current Direction
- Backend remains the authority for business logic, validation, pricing, ownership, and persistence.
- Backend entity naming may remain broader than a given UI surface when backend authority spans multiple actor roles and the UI is intentionally actor-scoped.
- Mobile consumer experience should behave as:
  - public capability shell
  - private authenticated capability
  - auth-entry interruption inside the public shell
- Consumer BFF remains the mobile boundary to backend.
- Vendor experience remains store-scoped and backend-authorized.

## Preferred Design Style
- Structural ownership over redirect patching.
- Canonical contracts over per-client interpretation.
- Centralized auth/session authority over local storage-driven guesses.
- Additive evolution of existing domain models over parallel systems.
- Clear module boundaries over mixed-responsibility implementations.
- Framework-aware edges with framework-light core logic when practical.

## Current Maturity Truth
- Direction is increasingly correct.
- Mobile auth/routing has required multiple corrective iterations.
- Cross-repo consistency is improving but still vulnerable to drift.
- Modularity intent exists across repos, but real separation quality is still uneven in several areas.

## Near-Term Heading
- Remove remaining legacy route residue where it no longer matches the preferred model.
- Keep feedback, auth-entry flow, and capability ownership consistent across surfaces.
- Move vendor onboarding toward store-type-scoped default category assignment so new stores become product-authoring-ready without manual superadmin category bottlenecks.
- Update memory whenever architecture direction or product intent materially shifts.

## Source References
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/route-domain-model.md`
