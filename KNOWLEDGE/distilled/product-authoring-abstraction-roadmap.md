# Product authoring abstraction roadmap

Status: implementation complete for the retail-only rollout; live browser and cross-repository verification remain before release.

Detailed evidence: `REPORTS/TASK-product-authoring-abstraction-analysis.md`.

## Current position

- The backend already has a product `type` field, `ProductType` enum, `ProductPersistenceStrategy` contract, and `ProductStrategyResolver`.
- Only the retail strategy is implemented. `wholesale` and `virtual` are declared but unsupported at the resolver boundary; farm and service are not declared.
- Store category assignment and `ProductPolicy::assignCategory()` already provide a strong authorization boundary.
- Categories already carry specifications and attributes used by product authoring, but no product authoring profile/capability contract.
- Product SKU is globally unique and allocator-backed. Product-level SKU should remain universal; variant SKU should be conditional on variant capability.
- Vendor forms, backend requests, imports, and client schemas are retail-shaped.
- The vendor portal has no dedicated capability/profile page; the current account menu exposes identity and store setup status but not assigned categories or product-authoring scope.

## Target direction

Use the authorized category as the vendor's product-authoring entry point:

```text
store_categories authorization
        → category authoring profile
        → product type + capabilities
        → authoring contract + persistence strategy
```

Avoid a bulky product-to-type relationship unless evidence shows categories cannot resolve one deterministic profile. Do not overload the existing category taxonomy `type` field.

## Capability model to validate

- product SKU required;
- variants supported/required;
- customer-selectable options supported;
- inventory supported;
- base price supported;
- specifications supported;
- images required/supported;
- bulk import supported.

## Roadmap

1. Decide category-to-profile cardinality, universal SKU semantics, product-vs-variant SKU semantics, and initial supported families.
2. Add a lightweight category-owned authoring profile and expose it through authorized-category/bootstrap contracts.
3. Move backend validation and persistence behind profile/strategy resolution; conditionally validate variants, inventory, and variant SKUs.
4. Make vendor create/edit UI render common fields plus profile capabilities; keep server-side authorization authoritative.
5. Split bulk import into explicit profile contracts while preserving the existing retail import.
6. Align vendor, consumer, and mobile product schemas and commerce behavior for each actually supported family.
7. Backfill/validate existing data, activate one profile at a time, and verify with cross-repository tests and runtime personas.

Implementation status:

- Phase 0 — complete: Dockerized Boost/PHP runtime and Codex MCP bootstrap.
- Phase 1 — complete: category-owned retail authoring profile authority and bootstrap contract.
- Phase 2 — implemented: profile-aware backend request boundary and capability rejection with retail strategy compatibility.
- Phase 3 — implemented: vendor profile metadata and capability-aware authoring surfaces.
- Phase 3A — implemented: vendor capability profile reachable from the account menu.
- Phase 4 — implemented: import preflight and processing use the canonical profile resolver.
- Phase 5 — audited: consumer/mobile retail compatibility preserved; no new family exposed.
- Phase 6 — locally verified; live browser personas and the full cross-repository contract suite remain before release, documented in `REPORTS/TASK-product-authoring-abstraction-implementation-phases1-6.md`.

Manual sibling maintenance retained in scope: backend `modules_statuses.json` no longer contains the irrelevant `Enum` entry.

Implementation must preserve existing retail products, store-category authorization, global product SKU uniqueness, and backend-owned sellability/fulfillment rules.

## Vendor capability profile

The future vendor profile is a read-oriented capability snapshot answering:

- vendor/store identity and readiness;
- assigned categories;
- product profile/type resolved for each category;
- available capabilities: SKU, variants, customer options, inventory, specifications, images, and import;
- unavailable capabilities and human-readable reasons;
- direct actions to complete setup or enter the relevant authoring flow.

It should be reachable from the account menu and onboarding-aware dashboard, use a summary-first responsive layout, and avoid becoming a duplicate authorization system. The backend remains the authority; the profile explains the current authority to the vendor. The same canonical capability contract should feed the profile and product-authoring bootstrap where practical.
