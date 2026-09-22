# Mobile design-system Slice 83 — Product page bottom

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice83-product-page-bottom`
Feature commit: `aa9dc3e`
Story branch: `mobile-design-system/main`
Story merge: `0a777c8`

## Problem statement

`ProductPageBottomView` still used NativeWind and direct native text/touchable
styling for inventory messaging, store/chat actions, and purchase controls.

## Confirmed facts

- Authenticated and guest purchase paths use different existing action flows.
- Store press, inventory messaging, PolygonButton dimensions, and route guards
  are existing behavior boundaries.

## Assumptions

Owned layout, text, icon, theme, and pressable contracts preserve both auth
paths and the existing purchase action semantics.

## Root cause analysis

The component predated the design-system boundary and encoded layout, colors,
spacing, and typography in utility classes and direct primitives.

## Affected modules

- `modules/core/components/ProductPageBottomView.tsx`
- `modules/core/components/__tests__/ProductPageBottomView.test.tsx`

## Solution strategy

Move layout to Box, route labels and icon colors through Text/Icon/theme, use
native pressables for store/chat actions, and cover the guest purchase boundary.

## Side effects

No auth status logic, route guard, inventory text, or purchase callback changed.

## Verification steps

See the paired verification report.
