# Mobile design-system Slice 55 — COD payment instructions

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice55-cod-payment`
Feature commit: `a2cb9a6`
Story branch: `mobile-design-system/main`
Story merge: `b8314e2`

## Problem statement

The cash-on-delivery instruction panel still depended on NativeWind classes,
fixed utility widths, and a hardcoded icon color.

## Confirmed facts

- The panel displays four payment and delivery instruction lines.
- It is a presentational child of the payment screen and owns no payment
  mutation or API behavior.

## Assumptions

Owned layout, typography, icon, and theme contracts can preserve the panel
content while allowing the text column to grow naturally across platforms.

## Root cause analysis

The panel predated the design-system boundary and encoded its spacing, widths,
text alignment, separator, and icon color in NativeWind or literal values.

## Affected modules

- `components/cart/payment/CODPaymentComponent.tsx`
- `components/cart/payment/__tests__/CODPaymentComponent.test.tsx`

## Solution strategy

Use `Box`, `Icon`, and `Text` with theme colors and a small native stylesheet;
replace fractional width utilities with a flexible content column and retain
the four instruction strings verbatim.

## Side effects

No order placement, payment validation, API, navigation, or copy behavior
changed.

## Verification steps

See the paired verification report.
