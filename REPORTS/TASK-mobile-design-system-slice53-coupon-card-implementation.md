# Mobile design-system Slice 53 — Coupon card

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice53-coupon-card`
Feature commit: `e2272ed`
Story branch: `mobile-design-system/main`
Story merge: `00d8afa`

## Problem statement

The shared `ShippingCoupon` card still depended on NativeWind classes and
utility class composition, preventing it from using the owned cross-platform
design-system primitives.

## Confirmed facts

- The card is consumed by the voucher center and checkout voucher list.
- Its visible coupon copy and fixed-height two-pane layout are existing product
  behavior.
- No API, navigation, or mutation contract is owned by this component.

## Assumptions

The owned `Box`, `Text`, and theme contracts provide the same native/web-safe
layout and typography boundary for this presentational card.

## Root cause analysis

The component predated the design-system boundary and encoded spacing,
colors, borders, and typography through NativeWind utilities.

## Affected modules

- `components/common/CouponComponent.tsx`
- `components/common/__tests__/CouponComponent.test.tsx`

## Solution strategy

Replace utility classes with owned layout primitives, theme color tokens, and a
typed `style` escape hatch while preserving the existing copy and full-height
card panes. Add a focused rendering test for the visible coupon contract.

## Side effects

No voucher data, checkout flow, API request, or navigation behavior changed.

## Verification steps

See the paired verification report.
