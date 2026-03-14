# Task Report

## Title
Store onboarding rollout chunk 4 analysis

## Problem Statement
Chunk 3 closed the direct post-store-creation UX, but product authoring is still guarded only by store existence. Legacy stores that exist without any assigned categories can still enter `/products/create` even though they are not authoring-ready.

## Confirmed Facts
- Vendor product routes currently call `requireVendorStoreGuard(...)`, which only checks whether `authUser.store` exists.
- Browser verification confirmed:
  - `vendor_with_store_no_categories` can currently stay on `/products/create`
  - `vendor_with_store_with_categories` can stay on `/products/create`
- `store-required` currently redirects any store-backed user to either the intended route or `/store-created`.
- `store-created` currently treats any store-backed user as onboarding-complete.
- Backend vendor user payload currently loads `store` but does not expose an explicit readiness field or category count.

## Root Cause Analysis
- The vendor auth/session surface knows only `store exists` versus `store missing`.
- The frontend cannot distinguish:
  - no store
  - store exists but categories are not assigned
  - store exists and is authoring-ready
- As a result, legacy incomplete stores fall into the same branch as fully ready stores.

## Affected Modules
- Backend vendor user payload
- Vendor auth user schema
- Vendor store guard and navigation helpers
- Vendor `store-required` and `store-created` routes
- Product authoring entry routes that rely on store guard behavior

## Solution Direction
- Extend the backend vendor user payload with a small store-readiness signal:
  - category count and/or boolean readiness
- Extend the vendor session schema to carry that readiness signal
- Split guard behavior:
  - no store -> `/store-required`
  - zero-category store -> remediation route
  - ready store -> allow product flow
- Update `store-required` and `store-created` so zero-category stores are not treated as fully onboarded

## Side Effects To Verify
- No-store persona still routes to `/store-required`
- Zero-category persona routes to remediation instead of product authoring
- Category-authorized persona still reaches product authoring
- Store-created success route does not misclassify zero-category stores as ready
