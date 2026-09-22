# Mobile design-system Slice 54 — Payment method row

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice54-payment-method`
Feature commit: `7adacb9`
Story branch: `mobile-design-system/main`
Story merge: `feb4649`

## Problem statement

`PaymentMethodView` still used NativeWind, the legacy Colors constant, and an
unlabelled touch target for payment-method navigation.

## Confirmed facts

- The row is rendered from payment methods supplied by the payment-screen
  hook.
- Its method-specific icon selection, label, and Expo Router link are existing
  behavior.
- It has no data mutation or API responsibility.

## Assumptions

Owned `Box`, `Icon`, `Text`, theme, and native `Pressable` contracts can retain
the row’s cross-platform layout while making its action accessible.

## Root cause analysis

The row predated the owned design-system boundary and encoded layout and color
through utility classes and a global light-only palette.

## Affected modules

- `components/cart/payment/PaymentMethodView.tsx`
- `components/cart/payment/__tests__/PaymentMethodView.test.tsx`

## Solution strategy

Use owned primitives and theme border/primary tokens, retain the existing
method icon mapping and link target, and give the row a labelled button
contract with a focused regression test.

## Side effects

No payment method data, route target, payment request, or order behavior
changed.

## Verification steps

See the paired verification report.
