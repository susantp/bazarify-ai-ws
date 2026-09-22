# Mobile design-system Slice 56 — IME Pay instructions

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice56-imepay-payment`
Feature commit: `c7629d0`
Story branch: `mobile-design-system/main`
Story merge: `10b10a5`

## Problem statement

The IME Pay instruction panel still used NativeWind layout and literal muted
colors, which kept it outside the owned cross-platform design-system boundary.

## Confirmed facts

- The panel displays an introductory IME Pay message followed by four ordered
  instruction lines.
- It is presentational and does not initiate payment or own API behavior.

## Assumptions

Owned layout, typography, icon, and theme contracts can preserve the panel
hierarchy and copy on native and web-compatible runtimes.

## Root cause analysis

The panel predated the design-system boundary and encoded spacing, alignment,
background, and text colors through utility classes.

## Affected modules

- `components/cart/payment/ImePayPaymentComponent.tsx`
- `components/cart/payment/__tests__/ImePayPaymentComponent.test.tsx`

## Solution strategy

Replace utility classes with `Box`, `Icon`, and `Text`, source muted panel
colors from the theme, and retain the existing icon, copy, and step order.

## Side effects

No payment redirect, validation, API, navigation, or copy behavior changed.

## Verification steps

See the paired verification report.
