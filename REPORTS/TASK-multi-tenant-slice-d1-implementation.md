# Multi-tenant Slice D1 — implementation

Date: 2026-09-26

Repository: backend
Feature branch: `codex/multi-tenant-slice-d1-backend`
Feature commit: `4eb74e95196b5eaac69bed2cb16742f917490888`

Backend story merge: `72d35f27eef0bd5e30922b7fc06051a3839d7a85`

## Problem statement

Convert product, draft, import, media, category-assignment, and store-selection access from owner-first store inference to the selected tenant context and its authorized stores, preserving the existing authoring, review, publication, and buyer boundaries.

## Confirmed facts

- Slice C provides a validated `TenantContext` with the selected membership, effective roles, and authorized store UUIDs.
- Products, drafts, and imports remain store-owned; categories and authoring metadata remain platform-owned, with store category assignments defining authoring permission.
- The original backup population did not include a target store UUID. The old backup restore command relied on product creation's implicit owner-store fallback.
- The only source call to `createFromBackup` is the registered `seed:backup-product` command.

## Assumptions

- Tenant staff product access is read-only and limited to stores authorized by their role and selected tenant. Draft authoring remains vendor-owner scoped; raw admin review remains platform controlled.
- A legacy backup restore is an explicit operator action and must name the destination store instead of choosing one from a user record.

## Root cause analysis

The prior product APIs and policies inferred a single store from a user owner relation. That fails for users with multiple memberships or stores and cannot represent the operator's explicitly assigned store set. Removing the fallback also exposed that the legacy backup command had no explicit destination. Both paths now use explicit authorized or operator-selected store identity.

## Affected modules

- `Modules/Tenancy`: centralized platform-scope and authorized-store accessors.
- `Modules/ProductManagement`: product list/direct-ID policies, product creation, category assignment, draft start/access, import list/target access, image deletion, and retail/wholesale persistence strategy contracts.
- `Modules/Core`: explicit destination-store input for legacy backup restore and its regression test.

## Solution strategy

- Resolve platform-wide scope only from the explicit platform context; resolve tenant operations from `TenantAccess` and `TenantContext` authorized stores.
- Permit tenant roles to read only authorized products; keep product writes and category assignment within existing vendor/platform boundaries.
- Keep vendor drafts author-scoped and imports vendor-store-scoped; reject direct resource IDs outside those boundaries.
- Union assigned categories across the selected actor's authorized stores while keeping category records platform scoped.
- Derive image deletion targets from persisted image/product/variant ownership, not a client-provided storage path.
- Remove the ProductImport actor scope and implicit persistence-strategy store inference. Require a concrete store UUID for backup restore; the console command validates the selected store before restoring.
- No response envelope or API schema changed; consumer, mobile, and vendor contract mirrors are not in D1 scope.

## Side effects

- Tenant administrator, sales manager, and operator product views are scoped read-only capabilities; tenant operators remain limited to assigned stores.
- `seed:backup-product` now requires a `store_uuid` argument. Missing/unknown destinations cannot silently place products in an inferred store.
- No data backfill, new migration, or infra/host-routing change was made.

## Verification steps

See `TASK-multi-tenant-slice-d1-verification.md` for exact suite, static-analysis, formatter, Octane, CLI, and residue results.
