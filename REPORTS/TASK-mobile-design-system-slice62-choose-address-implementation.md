# Mobile design-system Slice 62 — Choose address prompt

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice62-choose-address`
Feature commit: `76ed53e`
Story branch: `mobile-design-system/main`
Story merge: `a5a5f12`

## Problem statement

The unauthenticated delivery-location prompt still used NativeWind, a direct
touchable, and utility-styled text instead of owned controls.

## Confirmed facts

- The prompt displays a heading, explanatory delivery-location copy, and a
  sign-in action.
- It has no callback or API responsibility in the current surface.

## Assumptions

Owned `Box`, `Text`, and `Button` contracts preserve the prompt and its future
cross-platform action boundary.

## Root cause analysis

The component predated the design-system boundary and encoded spacing,
background, padding, and typography through NativeWind.

## Affected modules

- `components/common/ChooseAddressComponent.tsx`
- `components/common/__tests__/ChooseAddressComponent.test.tsx`

## Solution strategy

Use owned layout and typography primitives plus the shared primary Button,
retaining all visible copy and the action label.

## Side effects

No authentication, address, navigation, API, or callback behavior changed.

## Verification steps

See the paired verification report.
