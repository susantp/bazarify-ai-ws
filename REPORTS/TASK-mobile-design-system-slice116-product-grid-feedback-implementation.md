# Mobile design-system Slice 116 — product-grid feedback implementation

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

Vendor product lists rendered a blank branch for query errors and no content
for a successful empty response.

## Confirmed facts

- `InfiniteProductGrid` is shared by vendor product lists, marketplace search,
  and the home recommendation list.
- Vendor list queries are React Query infinite queries with an existing
  `refetch` method.
- Owned design-system `EmptyState` and `ErrorState` components provide the
  existing presentation and action contracts.
- The fetch helper already writes stable `[fetch-boundary]` diagnostics and
  captures failed requests in Sentry.

## Assumptions

- Vendor surfaces own vendor-specific empty copy and retry affordances.
- Other grid callers retain their current state ownership unless they pass the
  new optional error-state component.

## Root cause analysis

The generic grid returned an empty nested view for errors and received no
empty-list component from the vendor callers. Those states had no visible
feedback.

## Affected modules

- `modules/core/components/InfiniteProductGrid.tsx`
- `modules/vendor/components/VendorProductGridFeedback.tsx`
- `modules/vendor/components/VendorProducts.tsx`
- `modules/vendor/components/VendorTopProducts.tsx`
- Focused tests for generic list-state delegation and vendor feedback actions.

## Solution strategy

Add an optional `listErrorComponent` to the generic grid. Add a small shared
vendor composition using owned `EmptyState`/`ErrorState` components. Pass
surface-specific empty copy and retry via each query's existing `refetch`
function. Keep loading, pagination, query keys, API contracts, routes, and
search/home behavior unchanged.

## Side effects

Vendor store pages now show clear empty and error states and can retry a failed
query. No native modules, build configuration, product data contract, or
navigation behavior changed.

## Verification steps

- Focused Jest tests cover empty content, error-state delegation, and retry.
- Run TypeScript, touched-file lint/format, and `git diff --check` with Bun.
- Verify feature/story refs and keep mobile `release-next` unchanged.
