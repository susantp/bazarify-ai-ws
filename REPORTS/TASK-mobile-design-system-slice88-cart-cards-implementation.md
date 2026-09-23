# Mobile design-system Slice 88 — cart cards implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice88-cart-cards`
Feature commit: `ecc10c6`
Story branch: `mobile-design-system/main`
Story merge: `f463ee5`

## Problem statement

`useCartCardsHook` still used a NativeWind spacer, a className-bearing Paper
Card wrapper, and legacy `ThemedText` for the empty-cart state.

## Confirmed facts

- Cart data and mutation callbacks come from the existing `useCartHook`.
- The hook returns the existing `CARDS` collection consumed by the cart screen.
- Cart item keys and all increment/decrement/remove callbacks are existing
  behavior boundaries.

## Assumptions

Replacing the wrappers with owned primitives preserves the cart screen's
collection contract and visual hierarchy.

## Root cause analysis

The hook predated the owned design-system boundary and encoded its two simple
presentation states with utility classes and a legacy theme text component.

## Affected modules

- `modules/cart/hooks/useCartCardsHook.tsx`
- `modules/cart/hooks/__tests__/useCartCardsHook.test.tsx`

## Solution strategy

Use `Box` for the spacer and cart surface, `Text` for the empty state, and
typed native styles for dimensions and overflow. Cover the empty-cart branch
with a focused hook harness test.

## Side effects

No cart query, item key, mutation callback, or `CARDS` title changed. The
audited count remains 26 only because a dead commented-out NativeWind example
block remains in the hook for the next cleanup boundary.

## Verification steps

See the paired verification report.
