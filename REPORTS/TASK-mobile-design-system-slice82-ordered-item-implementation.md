# Mobile design-system Slice 82 — Ordered item

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice82-ordered-item`
Feature commit: `06e039f`
Story branch: `mobile-design-system/main`
Story merge: `6d058c0`

## Problem statement

`OrderedItem` still used NativeWind and direct native image, text, and touchable
styling for order summaries and actions.

## Confirmed facts

- Order item content and dates are derived from the supplied order data.
- Tracking and return actions route through the existing Expo Router logic.

## Assumptions

Owned image, layout, text, theme, and pressable contracts preserve the current
order summary and route behavior.

## Root cause analysis

The order item predated the design-system boundary and encoded spacing, colors,
typography, and action borders in utility classes.

## Affected modules

- `components/account/order/OrderedItem.tsx`
- `components/account/order/__tests__/OrderedItem.test.tsx`

## Solution strategy

Move content to owned Image/Box/Text contracts, use theme colors for the date
and action surfaces, preserve route calculations, and add focused routing
coverage.

## Side effects

No order identifiers, date format, action route, or payload semantics changed.

## Verification steps

See the paired verification report.
