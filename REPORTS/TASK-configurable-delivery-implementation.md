# Configurable delivery — Slice A implementation

Date: 2026-10-06  
Mode: APPLY  
Plan: `REPORTS/TASK-configurable-delivery-plan.md`  
Analysis: `REPORTS/TASK-configurable-delivery-analysis.md`

## Problem statement

Establish the tenant/store policy and delegated-permission foundation needed for vendor-authored delivery settings, without implementing product delivery authoring, quotes, checkout fees, or tracking promises ahead of their planned slices.

## Confirmed facts

- Backend is the authority for tenant membership, Spatie team scope, store assignment, permission grants, and the existing `stores.delivery_mode` field.
- Permission discovery scans module `PermissionType` enums; the new permissions were added to the existing delivery enum and verified by the existing discovery service.
- Vendor membership management already exposes tenant-admin grant controls and strict schemas/actions for tenant-scoped membership data.
- The approved plan defines tenant defaults, nullable store overrides, server-owned versions, explicit permission grants, and no duplicated execution-mode field.

## Assumptions

- Slice A introduces the persisted configuration and permission boundary; product settings, delivery form, calculator, buyer contracts, and order snapshots remain for B–F.
- Tenant and store configuration routes are internal vendor/admin APIs; consumer and mobile do not consume them in this slice.

## Root cause analysis

Before this slice, the current delivery API stored only the store execution mode. It had no tenant-owned delivery defaults, no store override record, and no dedicated product-delivery capability grants. A vendor UI could not safely author settings until those authorities and read/write contracts existed.

## Affected modules

- Backend `Modules/Tenancy`: policy manager, tenant policy model/controller, store-policy extension, product-delivery grant controller, membership projections, route registration, and tenant-context permission cache reset.
- Backend `Modules/Vendor`: store policy model/relationship and migration.
- Backend `Modules/OrderManagement`: existing delivery permission enum extended with product and fee configuration names.
- Backend `Modules/AuthManagement`: permission discovery regression test.
- Vendor auth module: strict schemas, server actions, and tenant-member permission controls.

## Solution strategy

- Add one versioned `tenant_delivery_policies` row per tenant and one nullable-override `store_delivery_policies` row per store, with tenant/store foreign-key ownership and actor/change metadata.
- Keep `stores.delivery_mode` as the sole execution-mode field.
- Validate finite policy fields, reject unknown keys, require optimistic `expected_version`, normalize service-area selectors, enforce effective preparation bounds and tenant caps, and expose inherited effective configuration.
- Register `delivery.product.configure` and `delivery.fee.configure` through the existing enum discovery. A tenant admin may grant/revoke only these two booleans for an active same-tenant vendor assigned to exactly one store. Existing delivery execution permission remains separate.
- Clear loaded roles and permissions before evaluating a user under another Spatie team and at tenant request boundaries.
- Allow authorized store members to read effective store policy; restrict configuration writes to tenant admins and delegated permission writes to the tenant admin boundary.
- Add strict Vendor response parsing for the membership grant fields and existing store-mode/configuration response variants.

## Side effects

- Introduces two backend tables through the ordered Tenancy and Vendor module migrations. Feature tests execute the migrations against a fresh test database; no shared database reset or data migration was performed.
- Tenant membership list payload now includes two required booleans. The Vendor strict schema and UI consume both fields in the same slice.
- The first actual tenant/store policy configuration UI is not part of Slice A; no end-user UI configuration capability is claimed yet.

## Verification steps

- Backend command, invoked from infra with both environment files and FrankenPHP:
  `php artisan test Modules/Tenancy/tests/Feature/DeliveryPolicyManagementTest.php Modules/AuthManagement/tests/Unit/AuthorizationServicePermissionDiscoveryTest.php Modules/Tenancy/tests/Feature/TenantMembershipManagementTest.php Modules/Tenancy/tests/Feature/TenantContextTest.php Modules/OrderManagement/tests/Feature/Http/Controllers/Order/DeliveryOperationsTest.php`
- Backend explicit PHPStan path analysis covers every touched production Module file because the default config excludes Modules.
- Backend changed-path Pint and `git diff --check` pass.
- Vendor Bun schema test, `bunx tsc --noEmit`, touched-path ESLint, Prettier, and `git diff --check` pass.
- Residue scan confirms new models/controllers/migrations/routes/actions/schemas/tests are consumed or registered; no session TODO/FIXME, placeholders, or untracked artifacts remain after commit.

## Delivery checkpoint

- Backend feature commit: `15d5e95268ad4218d12745dce8f1fb34a8368307` on `codex/configurable-delivery-slice-a-backend`; base story/release tip: `44530875f6664ece6a4cea3c119f7734a630c098`.
- Vendor feature commit: `571a50c76f75a488da95b3c01035dfec273304f9` on `codex/configurable-delivery-slice-a-vendor`; base story/release tip: `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`.
- Both feature commits are local and unpushed. Story merges and subsequent destination pushes remain behind their separate approval gates. No `release-next` ref changed.


## Slice B — product delivery authoring (2026-10-07)

### Problem statement

Add product preparation, delivery eligibility and per-unit surcharge authoring to the existing resumable product draft flow, preserving tenant configuration authority, permissions and product publication review.

### Confirmed implementation

- Backend ProductManagement owns `ProductDeliverySettings` as a nullable per-product override. Missing settings inherit effective tenant/store policy; direct product API creation, import processing and backup restore do not invent product overrides.
- Workflow v2 adds `delivery` between `options` and `media`. Editable v1 drafts are upgraded idempotently, media payloads are retained, review completion is invalidated, and submitted snapshots are not rewritten.
- Backend resolves finite labels/renderers/bounds and inherited source, validates active assigned vendor and named product/fee grants, validates on delivery save/continue and again on review/approval, and persists only at the existing admin-approved publication boundary.
- Vendor consumes the descriptor through a focused delivery step, preserves null to clear an override, hydrates edit values, shows review data and submits the existing review ticket. The initial fallback now presents human-readable labels.

### Affected modules

- Backend ProductManagement: Product delivery settings model/migration, draft workflow migration, policy projection/validation/persistence, draft API serialization, and workflow tests.
- Vendor product management: finite draft schema, delivery/review step components, existing draft controller/forms/navigation/footer integration, and Bun schema tests.

### Side effects and scope

- Adds two ProductManagement migrations: a product settings table and a versioned upgrade of editable draft rows.
- No quote calculation, public product projection, checkout shipping fee, delivery promise snapshot, payment-provider integration, or release promotion is included.
- Continuing past the delivery step requires an active tenant delivery policy. The tenant settings UI is Slice C. The backend guard was preserved.

### Verification

See the paired verification report's Slice B section. B1–B6 are covered by the named tests and API regressions there.

### Delivery checkpoint

- Backend commit `f0efafdf31ad01e8174fd50aa4f21c3da58523a3` on `codex/configurable-delivery-slice-a-backend`; based on story `44530875f6664ece6a4cea3c119f7734a630c098`.
- Vendor commit `70887158219f5a66770e3b5aa285b96437a5e1c0` on `codex/configurable-delivery-slice-a-vendor`; based on story `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`.
- Following the user's approval, Backend feature and Vendor feature were pushed. The Backend remote feature received a one-line `StoreDeliveryPolicy` import-alias cleanup (`61829f476184b0fe2532e41b1b1179e3e88803de`) after the initial push. GitHub also applied the same source edit to its story branch. The local feature was fast-forwarded and merged into the local story so the current feature tip is an ancestor of the final story.
- Final delivery refs: Backend feature `61829f476184b0fe2532e41b1b1179e3e88803de`, story merge `4ed272b8e2e6f0f6a637a78f07d74cf240914195`; Vendor feature `70887158219f5a66770e3b5aa285b96437a5e1c0`, story merge `d411799c7821c945a19907c9094a94001151afc6`. Local, tracking and live feature/story refs match; each feature tip is an ancestor of its story and both worktrees are clean. `release-next` remains unchanged in both repos (Backend `44530875f6664ece6a4cea3c119f7734a630c098`; Vendor `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`).

## Slice C — tenant/store configuration and public product estimate (2026-11-25)

### Problem statement

Add tenant/store delivery configuration, server-authoritative destination estimates, a Consumer BFF contract, and native product delivery feedback while preserving tenant policy authority and keeping checkout/accounting unchanged.

### Confirmed implementation

- Backend adds a focused coverage matcher and safe integer quote calculator, resolves inherited effective policy, validates active published products and available variants, and emits only the finite public estimate/status payload. Coverage precedence is postal, city, region, country; missing selectors and inactive/unconfigured policy produce explicit states. Duplicate equally-specific policy rules are rejected.
- Vendor adds tenant defaults and per-store override forms to Workspace Stores, uses versioned backend reads/writes, supports inheritance and field-keyed validation/conflict feedback, and keeps the existing tenant capability boundary.
- Consumer adds a UUID-guarded delivery-quote BFF route and strict discriminated payload schema. It suppresses the shared default authorization header on this public request, validates upstream success/error envelopes, and returns enveloped failures.
- Mobile replaces fabricated date/fee copy and the unconsumed fixed free-delivery badge with an owned design-system delivery estimate. It requests a preview for the selected available variant, quantity, and destination and renders available, unavailable, or not-yet-configured states.

### Affected modules

- Backend Consumer route/controller and ProductDeliveryQuote API test; OrderManagement coverage, arithmetic and quote services; Tenancy policy normalization/validation and policy feature test.
- Vendor workspace stores page, manager, delivery configuration form/action, and strict policy schema.
- Consumer quote route and strict quote schema.
- Mobile product detail, owned delivery detail/estimate, quote service/schema, product-card dead badge removal and obsolete badge test removal.

### Side effects and scope

- Adds no tables or migrations, does not change product/order accounting, does not create an order, and does not enable payment collection. Product estimates remain previews; authoritative cart/checkout fee capture and order snapshots belong to Slice D.
- The existing `slice-c-delivery-qa` fixture was retained through the Browser, HTTP, and Android verification evidence capture. Its tenant policy was inactive at version 2 for the accepted Android unknown-state case; the fixture was removed after the approved Verification Gate.

### Delivery checkpoint — Verification Gate approved

- The user approved the Verification Gate with “verified” on 2026-11-25. The isolated `slice-c-delivery-qa` tenant fixture was removed transactionally after checking references. Tenant, membership, store, product, variant, actor, exact tenant-role pivot, and personal token now have zero rows; shared role count remained 7. Pre-cleanup checks found no order, delivery unit/run, allocation, refund, import, ticket, or other fixture-linked UUID rows.
- Backend feature `codex/configurable-delivery-slice-c-backend` is committed/pushed at `d8edb6bfba9f00bc1d9f53ca7af8d5918b03cdbb`; local/tracking/live story remains `4ed272b8e2e6f0f6a637a78f07d74cf240914195`; release remains `44530875f6664ece6a4cea3c119f7734a630c098`.
- Vendor feature `codex/configurable-delivery-slice-c-vendor` is committed/pushed at `ee945f32db4c58631a074b1cabc0b5df974f54f2`; local/tracking/live story remains `d411799c7821c945a19907c9094a94001151afc6`; release remains `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`.
- Consumer feature `codex/configurable-delivery-slice-c-consumer` is committed/pushed at `8b3c40ac107b5fe35f2c11cebf656a39a4700a29`; local story remains `86f26ebf5db488018bba64e6bdcb178da108308c` and no remote `configurable-delivery/main` exists. Live `origin/release-next` is `86f26ebf5db488018bba64e6bdcb178da108308c`, while local Consumer `release-next` is `06d058b3ecdc9b23a59bd2dec2b971437d465088`; this local/live divergence was not changed.
- Mobile feature `codex/configurable-delivery-slice-c-mobile` is committed/pushed at `ad3eef89e9ce3f709bde0febe31d0e9d002a4336`; local story and live `release-next` remain `af7a97215777711080ff85a7485a61fffdeaabc6`, and no remote `configurable-delivery/main` exists.
- All four feature worktrees are clean; feature local/tracking/live refs match. No story merge or release promotion occurred. Each feature-to-story local merge and destination push remains separately gated. No Slice D work is included.
