# Task Report

## Title
Admin onboarding IA and UI compaction cleanup

## Phase
Implementation

## Implemented Changes
- Moved the onboarding management route from `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/vendors/onboarding/page.tsx` to `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/settings/store-onboarding/page.tsx`.
- Renamed the page title from `Vendor Onboarding` to `Store Onboarding Settings`.
- Updated the admin sidebar entry in `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`:
  - label: `Store Onboarding`
  - path: `/settings/store-onboarding`
- Refactored `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`:
  - replaced the large static checkbox wall with a compact searchable category selector
  - used existing vendor `shadcn` primitives:
    - `Button`
    - `Popover`
    - `Command`
    - `ScrollArea`
  - kept a count-first selected-category summary with a compact preview chip list
  - retained onboarding-set save and bulk-apply behavior

## Scope Control
- Kept backend contracts unchanged.
- Kept the screen’s domain behavior unchanged; this slice only re-homed the route and compacted the UI.
- Left broader sidebar drawer behavior as a separate deferred follow-up.
