# Mobile design-system Slice 81 — Vendor banner

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice81-vendor-banner`
Feature commit: `2b7641a`
Story branch: `mobile-design-system/main`
Story merge: `6b1eac7`

## Problem statement

`VendorBanner` still used NativeWind and direct native touchable, text, and icon
styling for the query-backed vendor identity surface.

## Confirmed facts

- Store identity is loaded through the existing React Query vendor service.
- The banner presents the store name, authenticity marker, follower count, and
  Follow/Chat actions.

## Assumptions

Owned layout, text, icon, theme, and native pressable contracts preserve the
existing banner content and action boundaries.

## Root cause analysis

The banner predated the design-system boundary and encoded layout, colors,
spacing, and typography in utility classes and direct primitives.

## Affected modules

- `components/vendor/VendorBanner.tsx`
- `components/vendor/__tests__/VendorBanner.test.tsx`

## Solution strategy

Move layout to Box, route text and icon colors through theme-backed contracts,
use native Pressable action surfaces, and add focused query-backed rendering
coverage.

## Side effects

No vendor query key, store service, displayed labels, or action semantics
changed.

## Verification steps

See the paired verification report.
