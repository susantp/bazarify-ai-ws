# Mobile design-system Slice 58 — Card payment action

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice58-card-payment-action`
Feature commit: `c0bc849`
Story branch: `mobile-design-system/main`
Story merge: `b442836`

## Problem statement

The card-payment bottom summary still used NativeWind, the platform Button,
and the legacy Colors constant instead of the owned design-system contracts.

## Confirmed facts

- The summary displays subtotal, total amount, and the configured action label.
- The component does not currently receive an action callback, so its existing
  button wiring must remain unchanged in this slice.

## Assumptions

Owned `Box`, `Text`, and `Button` contracts preserve the presentational summary
without changing payment submission behavior.

## Root cause analysis

The summary predated the design-system boundary and encoded layout and palette
through NativeWind and a light-only platform control.

## Affected modules

- `components/cart/payment/CardPaymentBottomActionView.tsx`
- `components/cart/payment/__tests__/CardPaymentBottomActionView.test.tsx`

## Solution strategy

Use owned layout, typography, and button contracts while preserving subtotal,
total, currency formatting, and action label.

## Side effects

No payment submission, callback, API, navigation, or pricing behavior changed.

## Verification steps

See the paired verification report.
