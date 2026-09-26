# Multi-tenant Slice D2 — implementation

## Problem statement

Complete the D2 backend resource scope and finite dashboard surface while
keeping the existing vendor dashboard contract in sync. JavaScript and
TypeScript test tooling must remain Bun-native.

## Confirmed facts

- Backend feature branch: `codex/multi-tenant-slice-d2-backend`, based on
  backend story `multi-tenant/main` at `72d35f27eef0bd5e30922b7fc06051a3839d7a85`.
- Vendor feature branch: `codex/multi-tenant-slice-d2-vendor`, based on vendor
  story `multi-tenant/main` at `01576b78993beea4eee86c35348e5e7a7fa9704e`.
- Backend D2 feature commit `ccf4f92affc1e88d4b54c84d468eb5b464d2152c` and
  vendor D2 feature commit `44f480d6d8ec8f302c65c7c562c20d1d91cbeab3` are pushed
  and match their live origin feature refs. The story refs remain unchanged.
- D2 was locally no-ff merged and pushed to backend story `multi-tenant/main`
  at `ae09345bdfdbcaad41c617a772caa426dac8cf6b` and vendor story
  `multi-tenant/main` at `82272f9e770b7e82b0d199685b5cb1b0bbd99358`. Local,
  tracking and live refs match. Neither `release-next` branch changed.
- Existing dashboard behavior keeps a shared page, backend-authorized scope,
  readiness gating, period selection, and scoped data. See the matching
  `MAP/behavior-map.md` entry for preserved semantics.

## Assumptions and root cause analysis

The prior dashboard composition encoded scope and presentation decisions in
vendor components and resolved order actions outside the actual route map.
The backend therefore needs to own allowed sections, metrics, ordering and
action descriptors; vendor validates the finite contract and renders only
approved descriptors. Order access must resolve authorized stores from the
current tenant request context rather than a user's first store.

## Affected modules

- Backend `Modules/OrderManagement`: order list/detail authorization, status
  routes, and fulfillment item scope.
- Backend `Modules/Dashboard`: platform/tenant/store scope, aggregators, cache
  context, attention links, and finite versioned surface builder.
- Vendor `src/modules/dashboard`: strict surface schema, finite renderer,
  existing presentational components, and action-to-route mapping.
- Vendor `tests/` and `tsconfig.json`: Bun test modules live outside Next's
  production TypeScript input set.
- Brain Bun-only directives, runtime runbook, mistake ledger, active context,
  and task reports.

## Solution strategy

Use backend `OrderAccess` and dashboard scope services as the authorization
boundary. Keep buyer/vendor/platform access behavior explicit. Generate the
dashboard descriptor from authorized aggregates. Validate finite sections,
icons and internal actions with vendor Zod; render through a dashboard-specific
registry and map order actions to existing `/orders` routes. Convert every
vendor test to Bun's `bun:test`; do not use Node test/assert modules or Node/npm
tool commands.

## Side effects

Dashboard response presentation is selected by the backend while remaining
inside the existing endpoint/envelope and shared page. Vendor tests remain
outside Next production typechecking because the compiler does not resolve the
Bun-only test module. No data migration or infra change is part of D2.

## Verification steps and outcomes

- Backend focused D2 suite: 15 passed, 113 assertions.
- Backend PHPStan: configured 20/20 targets, no errors.
- Backend Pint: passed on explicitly named changed PHP files via FrankenPHP.
- Vendor `bun test`: 14 passed, 27 expectations; all six test files import
  `bun:test`.
- Vendor `bun run lint`: passed with exit code 0.
- Vendor `bun run build`: passed compile, TypeScript, static generation and
  route build; `/orders` and `/orders/[uuid]` are present.
- Vendor Bunx Prettier and both sibling `git diff --check` runs passed.
- Earlier Browser walkthrough exercised platform and ready-vendor dashboard
  views; platform-only sections stayed out of the vendor surface, and action
  links resolve to existing vendor order pages.
- FrankenPHP was reloaded after backend edits; `/health` returned HTTP 200.

## Remaining boundary

At report creation, D2 is verified, committed, pushed on both feature branches,
and merged into both story branches. The next planned slice is E. Backend and
vendor `release-next` promotion remains outside the authorization and is not
performed.
