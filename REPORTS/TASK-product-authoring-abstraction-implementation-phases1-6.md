# Product Authoring Abstraction — Phases 1–6 Implementation Evidence

Date: 2026-08-18
Status: implemented and locally verified

## Scope

This slice implements the retail-only authoring foundation. No new product family is activated. The backend remains authoritative for category authorization, product type, capability support, SKU allocation, and persistence strategy selection.

The manual backend maintenance change was intentionally retained:

- `modules_statuses.json` no longer contains the irrelevant `Enum` entry.

## Phase 1 — Category authoring profile authority

- Added nullable JSONB `categories.authoring_profile`.
- Backfilled existing category rows with an explicit active retail profile.
- Added `CategoryAuthoringProfileData`, `ProductAuthoringCapability`, and `CategoryAuthoringProfileResolver`.
- Extended the existing category authoring-context, assigned-category, and product-edit bootstrap responses.
- Category creation persists the server-owned retail profile.
- Missing profiles fail closed; malformed profiles and unsupported strategies are rejected.
- `Category::type` remains untouched, and `store_categories` remains the authorization authority.

## Phase 2 — Backend validation and persistence boundary

- Added `ProductAuthoringRequestResolver` between authorization and strategy persistence.
- Client product type must match the resolved server profile; the client does not select the strategy.
- Capability-backed request input is rejected when a resolved profile disables that capability.
- Existing retail persistence continues through `RetailProductStrategy`.
- Product SKU allocation and global uniqueness remain unchanged.
- Corrected the pre-existing fresh-database migration-order defect where the initial products migration indexed `created_by_user_uuid` before the later owner-column rename. The initial migration now indexes the historical `user_uuid` column.

## Phase 3 and 3A — Vendor authoring contract and capability profile

- Added vendor TypeScript and Zod contract types for the canonical authoring profile.
- Product create/edit state receives the resolved profile from the category bootstrap.
- Images, specifications, variants, and customer-option controls are capability-aware while preserving the current retail rendering.
- Added `/vendor-capabilities`, reachable from the vendor account menu.
- The profile explains store readiness, assigned categories, resolved product profiles, available capabilities, unavailable reasons, and backend authority without duplicating authorization.

## Phase 4 — Import boundary

- Import preflight resolves the same category authoring profile and rejects categories without a usable import capability.
- Import processing resolves the same profile before invoking the retail persistence strategy.
- The existing retail CSV/template, idempotency, grouped rows, image archive, variant, and draft-product behavior remain the intended contract.

## Phase 5 — Consumer/mobile contract gate

- Audited consumer and mobile category/product payload producers and schemas.
- Public category responses use explicit `only(...)` projections and do not expose the vendor authoring profile.
- No consumer, cart, order, fulfillment, pricing, or mobile behavior was changed because no new product family is activated.

## Phase 6 — Migration and operational verification

- Local migrations complete through `2026_08_18_101058_add_authoring_profile_to_categories_table`.
- Local verification reported 526 categories, 526 non-null authoring profiles, and 0 products in the fresh database.
- In-container FrankenPHP health endpoint returned `{"status":"ok","version":"1.0.0"}`.
- FrankenPHP workers were reloaded after backend edits.
- Approved runtime containers are API, Postgres, PgBouncer, and Redis. The queue worker was started only for bulk-import queue verification, then stopped; it is not part of the base runtime.

## Verification evidence

Passed:

- Profile unit and bootstrap regression suite: 13 tests, 46 assertions.
- Client type-conflict regression test.
- Profile-aware capability-disabled input regression test.
- Focused authoring bootstrap tests.
- Product-controller regression suite: 34 tests, 126 assertions.
- Product-import regression suite: 32 tests, 175 assertions.
- Migration and in-container health checks.
- Full PHPStan: no errors.
- Full Pint: passed.
- Vendor Prettier: all matched files pass.
- Vendor ESLint: passed.
- Vendor TypeScript check: passed.
- Vendor production build: passed, including `/vendor-capabilities`.

Verification scope still pending:

- Live browser persona verification and the full cross-repository contract suite were not run in this pass. No consumer or mobile behavior was activated or changed.

## Remaining follow-up

Run live browser persona verification and the full cross-repository contract suite before release. Do not activate a non-retail profile until its commerce semantics are specified and verified.
