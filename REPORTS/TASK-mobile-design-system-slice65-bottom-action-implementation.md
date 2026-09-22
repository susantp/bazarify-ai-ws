# Mobile design-system Slice 65 — Bottom action surface

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice65-bottom-action`
Feature commit: `ab36af7`
Story branch: `mobile-design-system/main`
Story merge: `2a74ab5`

## Problem statement

The shared bottom action container still depended on NativeWind and class-string
overrides, including one product-page caller.

## Confirmed facts

- The container renders children in reverse column order with a bordered
  surface.
- The product page supplies custom spacing through a class string.

## Assumptions

Owned `Box` and theme contracts preserve the container’s layout and surface
boundary while a typed style prop replaces the caller override.

## Root cause analysis

The container predated the design-system boundary and encoded direction,
border, surface, and caller spacing through NativeWind.

## Affected modules

- `modules/core/components/BottomActionView.tsx`
- `modules/core/components/__tests__/BottomActionView.test.tsx`
- `app/products/[uuid].tsx`

## Solution strategy

Use `Box` with `column-reverse`, theme border/surface tokens, and a typed style
prop; convert the product-page spacing caller to native style values.

## Side effects

No child ordering, payment/action behavior, navigation, or product content
changed.

## Verification steps

See the paired verification report.
