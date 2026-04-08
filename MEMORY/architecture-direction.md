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
- Move platform user visibility toward actor-scoped UI surfaces with `super-admin` as the default global user-management authority and vendors limited to transaction-scoped customer context.
- Keep platform-admin user lists summary-first, consumer/vendor-scoped at the UI surface, and backed by stricter role authorization than the canonical backend `users` entity.
- Keep list contracts optimized for scanning and filtering; richer actor details belong to separate detail surfaces rather than nested list payloads.
- For large selection surfaces on web/admin/authenticated routes, prefer selected-state plus incremental discovery (search-first or paginated) over eager-loading the full option universe into initial render.
- Prefer dedicated admin detail contracts for platform inspection instead of stretching self-service user endpoints across different authorization models.
- Keep admin navigation labels aligned with canonical domain ownership; use actor filters inside user-management surfaces rather than misleading route homes.
- Move product categorization away from a strict leaf-only assumption:
  - any sellable category node may become a product's primary category
  - sellability should be inferred from attached attributes, with specifications remaining optional metadata
  - store-category authorization should evolve to the same sellable-node model instead of remaining implicitly leaf-only
  - store onboarding/default sets and direct store-category grants should only carry sellable categories
  - store remediation/readiness should be based on sellable category grants, not raw category-row counts
  - consumer category pages should become browse surfaces at every level, showing both child categories and products for that category context
- Update memory whenever architecture direction or product intent materially shifts.

## Source References
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/route-domain-model.md`
