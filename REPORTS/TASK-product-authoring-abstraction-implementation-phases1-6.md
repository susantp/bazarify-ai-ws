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

## Browser validation checklist

Run these checks against the ready and non-ready vendor personas before release. The vendor onboarding surface is now separately validated; this checklist resumes product-authoring verification.

### Happy paths

- Ready vendor with one authorized leaf category opens `/products/create`, receives the backend profile, and sees common retail fields plus only enabled capabilities.
- Product SKU is visible and distinct from variant SKU; a normal retail product can be created successfully.
- Existing retail product opens in edit mode with its values, category profile, variants, inventory, images, and specifications preserved; a compatible update succeeds.
- Ready vendor with multiple authorized categories can switch categories and receives the corresponding backend-authorized authoring metadata; no unauthorized category appears.
- Vendor capability profile and product-create bootstrap agree on assigned categories, resolved profile, available capabilities, and blocked reasons.
- Retail import template/catalog/preflight/processing remains usable for valid grouped rows, images, variants, duplicate retries, and SKU allocation.

### Unhappy paths

- No-store vendor entering `/products/create` is routed to `/store-required`; store-type options are available after startup bootstrap and store creation remains blocked until a valid type is selected.
- Incomplete or zero-category vendor is routed to `/store-remediation` or `/onboarding` as appropriate and cannot access product authoring or KPI dashboard data.
- Unauthorized category selection, direct URL manipulation, forged product type, forged authoring profile, or disabled capability input is rejected by the backend; client metadata is not authoritative.
- Duplicate product SKU and duplicate variant SKU produce field-level or actionable backend validation feedback without partial persistence.
- Retail import with unauthorized categories, malformed rows, invalid grouped-row structure, duplicate SKUs, or invalid images fails with visible preflight/processing feedback and preserves idempotency.
- Empty attention data omits the “Needs your attention” card; an actionable item renders with its backend-provided severity, copy, and destination.
- API schema/4xx/5xx failures show a useful user-facing error, emit a developer-visible diagnostic, and do not leave the form in a false-success state.

## Remaining follow-up

Run live browser persona verification and the full cross-repository contract suite before release. Do not activate a non-retail profile until its commerce semantics are specified and verified.
