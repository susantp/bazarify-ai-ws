# Mobile design-system Slice 117 — vendor banner query feedback plan

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

The vendor store banner ignores a failed store query. When no data is available,
the banner renders an `N/A` store name and placeholder details instead of
showing a recoverable error.

## Confirmed facts

- `components/vendor/VendorBanner.tsx` owns the store query and currently reads
  only `data` and `isLoading`.
- The query already exposes `isError`, cached `data`, and `refetch` through
  React Query.
- The owned design system provides `ErrorState` with an action button.
- The shared fetch boundary logs transport/envelope/schema failures as
  `[fetch-boundary]` and sends exceptions to Sentry.
- The banner is used on the vendor overview and product/category routes.

## Assumptions

- If a failed refetch retains usable cached store data, keep rendering the
  existing banner. Show the blocking error only when the request failed and no
  cached data exists.
- Retry reuses the query's existing `refetch`; do not change the query key or
  endpoint.

## Root cause analysis

The component does not observe query error state. With no successful response,
the normal banner branch renders placeholder values as though it were loaded.

## Affected modules

- `components/vendor/VendorBanner.tsx`
- Focused VendorBanner query-state test.

## Solution strategy

After the initial loading branch, render the owned `ErrorState` when
`isError && !data`, with vendor-specific copy and a retry action invoking
`refetch`. Continue rendering the current banner when cached data exists,
including during failed background refreshes. Preserve all successful-banner
markup and query behavior.

## Side effects

Initial store-query failures become visible and retryable. Cached content,
route behavior, API contracts, and follow/chat affordances remain unchanged.
No new diagnostics are needed because the fetch boundary already records
failures.

## Verification steps

- Focused test covers the no-data error state, retry, successful recovery, and
  stale cached-data preservation.
- Run TypeScript, focused Bun Jest, lint, Prettier, and `git diff --check`.
- Follow the mobile feature-to-story branch cycle and keep `release-next`
  unchanged.
