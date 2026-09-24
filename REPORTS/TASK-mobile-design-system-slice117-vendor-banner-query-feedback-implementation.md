# Slice 117 — VendorBanner query feedback implementation

Date: 2026-09-24  
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`  
Feature branch: `codex/mobile-design-system-slice117-vendor-banner-query-feedback`  
Feature commit: `f08f2e2771f03b6e2e6e0e5fbcbaf35491b1ca10`  
Story merge: fast-forward to the same commit on `mobile-design-system/main`

## Problem statement

`VendorBanner` discarded the store query's initial failure and rendered a
misleading `N/A` banner. The story plan calls for owned retry feedback without
discarding useful cached banner data during a failed background refresh.

## Confirmed facts

- The feature branch started from the current story checkpoint `6b075b3`.
- The existing query key, fetch service, successful banner layout, and actions
  are unchanged.
- The shared design system already exports `ErrorState`.
- `scripts/ios-build-steps-dev.sh` forced iOS 15 while Expo Router's generated
  native source used a UIButton subtitle API requiring iOS 16.4.

## Assumptions

- A generic connection/retry message is appropriate for a failed initial store
  query; transport details should not be exposed in this banner.
- The existing store response is usable whenever cached `data` is present,
  even if a later refetch reports an error.

## Root cause analysis

The component read only `data` and `isLoading`, so it could not distinguish a
failed initial request from ordinary missing store fields. The iOS helper also
overrode the generated project's SDK-compatible deployment target.

## Affected modules

- `components/vendor/VendorBanner.tsx`
- `components/vendor/__tests__/VendorBanner.test.tsx`
- `scripts/ios-build-steps-dev.sh`

## Solution strategy

- Render the owned retryable `ErrorState` only when the query failed and no
  cached store data exists.
- Retry through the existing query's `refetch` callback.
- Keep the current banner for cached data after refresh failure.
- Align the iOS helper deployment target with the generated project's
  iOS 16.4 requirement.
- Remove two now-audited unused React imports from the touched TSX files.

## Side effects

No query key, API shape, successful rendering, or navigation/action behavior
changed. The iOS development build helper now requests iOS 16.4, matching the
generated native project.

## Verification steps

See the paired verification report:
`TASK-mobile-design-system-slice117-vendor-banner-query-feedback-verification.md`.

## Delivery

The feature branch was pushed to `origin`, fast-forwarded into
`mobile-design-system/main`, and the story branch push completed. The mobile
story is at `f08f2e2`; `release-next` remains at `8737b32`.
