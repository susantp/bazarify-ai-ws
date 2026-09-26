# Multi-tenant Slice E — implementation

## Problem statement

Finish the vendor workspace UX against the verified tenant context and
backend resource contracts from Slices C2, D1, and D2. Keep authorization in
the backend, expose only role-appropriate vendor UI actions, and provide
tenant-scoped member and store selection surfaces.

## Confirmed facts

- Backend implementation is on `codex/multi-tenant-slice-e-backend`, based on
  backend story `multi-tenant/main` at
  `ae09345bdfdbcaad41c617a772caa426dac8cf6b`.
- Vendor implementation is on `codex/multi-tenant-slice-e-vendor`, based on
  vendor story `multi-tenant/main` at
  `82272f9e770b7e82b0d199685b5cb1b0bbd99358`.
- Live fetched `release-next` refs were still backend `108104180a83595ad1fdc7888717fedf1038b3a0`
  and vendor `84a2ffccd8181cf5155acebcf36f518407f514dd` before this slice.
- Infra host routing remains deferred to Slice F. Consumer and mobile have no
  dashboard-summary parser for the request-only `store_uuid` addition.

## Affected modules

- Backend Dashboard: optional authorized store selection for tenant dashboard
  summaries; platform store selection and foreign tenant stores are rejected.
- Backend OrderManagement: authorized store filter in list queries and matching
  filter metadata/selected label.
- Backend ProductManagement: tenant-authorized store filters now affect the
  product query and reject foreign-store option labels.
- Vendor auth/workspace: centralized role-derived workspace capabilities,
  reusable route guard, workspace store filter, current-workspace store list,
  and tenant-member invitation/role/store-assignment UI.
- Vendor product/order/dashboard/admin routes and sidebar now use those
  capabilities. Tenant read-only roles do not receive product authoring,
  import, ticket-review, platform-user, or platform-vendor controls.
- Product inspection hides Edit and Status controls for read-only tenant
  actors. Order detail distinguishes platform-wide status control from
  vendor-only item fulfillment actions.

## Solution strategy

Keep the existing backend TenantContext and Spatie-authorized store lists as
the authority. A dashboard `store_uuid` selection narrows an already
authorized tenant context; order/product filters narrow the same backend
scope. The vendor derives presentation capabilities from the selected
workspace role projection, protects routes centrally, and uses backend
responses for member mutations. Platform review and whole-order authority
remain platform scoped.

All vendor tests and scripts use Bun. Test files use `bun:test`; Node test or
assert modules are not substitutes.

## Side effects

- Dashboard summary response shape is unchanged; only an optional query
  parameter was added.
- Existing draft, publication, and review APIs are unchanged.
- No database migration, fixture reset, consumer/mobile change, or infra
  change was made in this slice.

## Verification

See `TASK-multi-tenant-slice-e-verification.md` for test, static-analysis,
runtime, Browser, contract, and residue evidence.


## Delivery refs

- Backend feature `codex/multi-tenant-slice-e-backend` commit:
  `e860daf366dfb864f182a389e9e31f9f84efc7cc`.
- Backend story `multi-tenant/main` local no-ff merge, pushed and reconciled:
  `a473dc427bb97bb3bebd6221b72acbdae2455be5`.
- Vendor feature `codex/multi-tenant-slice-e-vendor` commit:
  `0b837deb3af41a1566c43329a4457fe3bf607ba2`.
- Vendor story `multi-tenant/main` local no-ff merge, pushed and reconciled:
  `8ef1b5eed9622fe5b6ff909232a08bd0eb887859`.
- Backend and vendor `release-next` were not advanced.
