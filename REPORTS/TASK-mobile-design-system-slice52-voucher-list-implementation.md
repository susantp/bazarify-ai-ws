# Mobile design-system Slice 52 — Voucher list

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice52-voucher-list`
Feature commit: `afefde8`
Story branch: `mobile-design-system/main`
Story merge: `ede94eb`

## Problem statement

`VoucherList` retained NativeWind layout and an unstable component-only FlatList
data shape in checkout.

## Confirmed facts

- The section renders a Voucher heading and three shipping coupon cards.
- The checkout hook consumes the component without a required layout prop.

## Assumptions

An owned container and stable item keys can preserve the voucher section while
the coupon card remains a separate migration boundary.

## Root cause analysis

The voucher list predated the owned design-system boundary and used a utility
class merge for its container.

## Affected modules

- `components/cart/checkout/VoucherList.tsx`
- `components/cart/checkout/__tests__/VoucherList.test.tsx`

## Solution strategy

Use owned `Box` and `Text` contracts, theme border tokens, and stable voucher
identifiers for the horizontal list.

## Side effects

No coupon content, checkout route, API, or mutation behavior changed.

## Verification steps

See the paired verification report.
