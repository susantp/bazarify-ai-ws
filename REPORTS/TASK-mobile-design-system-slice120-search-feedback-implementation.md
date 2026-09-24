# Mobile design-system Slice 120 — search feedback and identity

Date: 2026-09-25
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice120-search-feedback`

## Problem statement

Search results showed a route-local error message, had no success-empty state,
and assigned each product card a positional key. The search route should use the
owned feedback composition and stable product identity while preserving the
existing query, filters, pagination, and filter sheet.

## Confirmed facts

- The route already uses `useProductSearch`, which owns the query key, current
  query, selected filter serialization, pagination, and `refetch`.
- The existing `InfiniteProductGrid` accepts caller-provided empty and error
  components and uses a caller-provided list key extractor.
- Product search rows require UUIDs in the current response schema; the product
  collection itself may be absent or null.
- The feature branch started from story commit `294353f` on
  `mobile-design-system/main`; mobile `release-next` remains `8737b32`.

## Assumptions

- Existing route, API, response schemas, query keys, filter semantics,
  pagination, and backend behavior remain authoritative.
- Search feedback is a presentation change and retry must reuse React Query's
  existing `refetch` operation.

## Root cause analysis

The route did not pass empty/error feedback into the shared grid. Its error was
rendered separately, and its product renderer supplied an index as a React key
instead of using the product's UUID identity.

## Affected modules

- `app/(public)/(tabs)/search/[query].tsx`
- `app/(public)/(tabs)/search/__tests__/searchResults.test.tsx`

No Consumer, backend, API contract, dependency, or query-hook code changed.

## Solution strategy

- Compose the owned `EmptyState` and `ErrorState` through the existing
  `InfiniteProductGrid` props.
- Retry with `queryResult.refetch` and show generic network guidance, not
  transport details.
- Render the grid for success and error outcomes while retaining the existing
  loader for loading.
- Use the required product UUID through `keyExtractor`; remove the positional
  child key.
- Extend the route tests to cover retry, empty results, stable UUID identity,
  query continuity, selected-filter count, and no filter reset while retrying.

## Side effects

No endpoint, request shape, query cache, auth, or business rule changed. The
search query and filters remain in their existing atoms and the filter sheet
remains mounted across feedback states.

## Verification steps

See the paired verification report:
`REPORTS/TASK-mobile-design-system-slice120-search-feedback-verification.md`.
