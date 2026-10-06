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
