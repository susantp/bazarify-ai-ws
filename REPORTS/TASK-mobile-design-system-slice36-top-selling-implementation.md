# Mobile design-system Slice 36 — Top-selling implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice36-top-selling`
Feature commit: `f3957db`
Story branch: `mobile-design-system/main`
Story merge: `3ba8f9c`

## Problem statement

The top-selling product panel duplicated the same row markup three times and
used raw React Native/NativeWind styling with hardcoded presentation values.

## Confirmed facts

- The panel currently presents three identical demonstration items.
- Its image asset, product label, price, and section heading are the visible
  behavior to preserve.

## Assumptions

- The demonstration data should be local typed display data until a real API
  contract is introduced.
- The owned theme border token replaces the old gray border.

## Root cause analysis

Repeated markup made the panel difficult to update consistently and kept it
outside the owned, data-driven component boundary.

## Affected modules

- `components/product/TopSellingComponent.tsx`
- `components/product/__tests__/TopSellingComponent.test.tsx`

## Solution strategy

- Define one local display collection and map it into a reusable row shape.
- Use owned `Box`, `Image`, and `Text` contracts for layout and typography.
- Preserve the current three visible items and their image/price content.

## Side effects

The panel no longer contributes NativeWind classes and removes duplicated row
markup. No route, API, dependency, or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks.
