# Task Report

## Title
Admin onboarding IA and UI compaction cleanup

## Phase
Analysis

## Problem Statement
The onboarding management screen currently lives at `/vendors/onboarding`, which mixes configuration concerns into vendor-listing route space. The screen also renders the onboarding category set as a long always-expanded checkbox wall, which weakens scanability and does not fit the compact admin interaction style the vendor surface is moving toward.

## Confirmed Facts
- The current route file is `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/vendors/onboarding/page.tsx`.
- The admin sidebar currently exposes the screen as `Vendors` at `/vendors/onboarding`.
- The screen is backed by `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`.
- Category selection is currently rendered as a large static checkbox grid over all leaf categories.
- The vendor repo already includes `shadcn` primitives that fit a compact selector flow:
  - `command.tsx`
  - `popover.tsx`
  - `scroll-area.tsx`
  - `sheet.tsx`

## Recommended Direction
- Re-home onboarding management into a settings-owned route such as `/settings/store-onboarding`.
- Update sidebar IA so the entry reads like configuration, not vendor listing.
- Replace the long category grid with a compact searchable multi-select interaction using existing vendor `shadcn` primitives.
- Keep the rest of the onboarding management behavior intact in this slice.
