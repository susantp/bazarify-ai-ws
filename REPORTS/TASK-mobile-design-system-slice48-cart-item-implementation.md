# Mobile design-system Slice 48 — Cart item

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice48-cart-item`
Feature commit: `2680acf`
Story branch: `mobile-design-system/main`
Story merge: `0c5d3cc`

## Problem statement

`CartItem` retained NativeWind layout, hardcoded colors, and unlabelled touch
targets for remove and quantity actions.

## Confirmed facts

- Variant labels use the existing `shouldDisplayVariantLabel` guard.
- Inventory messaging covers out-of-stock, maximum, and low-stock cases.
- Remove, increment, and decrement callbacks are supplied by the cart hook.

## Assumptions

The existing line-item contract can use owned image, layout, typography, icon,
theme, and native pressable primitives without changing cart state behavior.

## Root cause analysis

The cart line item predated the owned design-system boundary and mixed
NativeWind with hardcoded color values.

## Affected modules

- `components/cart/CartItem.tsx`
- `components/cart/__tests__/CartItem.test.tsx`

## Solution strategy

Use owned `Box`, `Image`, `Text`, and `Icon` contracts with labelled native
pressables, preserving inventory, variant, price, and quantity semantics.

## Side effects

Cart controls now expose stable accessibility labels. No cart schema, API,
mutation, or navigation behavior changed.

## Verification steps

See the paired verification report.
