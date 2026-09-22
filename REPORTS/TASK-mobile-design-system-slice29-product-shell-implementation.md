# Mobile design-system Slice 29 — Product shell implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice29-product-shell`
Feature commit: `df89f74`
Story branch: `mobile-design-system/main`
Story merge: `05973f7`

## Problem statement

The product screen container and coupon information still used raw React Native
views/text and NativeWind styling inside an otherwise increasingly owned
product detail composition.

## Confirmed facts

- `ProductScreenContainer` is used by the product detail route.
- `ProductCouponDiscountInfo` is rendered inside the product generic-details
  composition.
- No caller used the container's optional `className` prop, so removing that
  unused styling escape hatch does not change a live contract.

## Assumptions

- The owned `Box` background, direction, and spacing tokens are the canonical
  replacement for the old container classes.
- The existing host remains the runtime boundary for smoke checks.

## Root cause analysis

These two product surfaces retained a parallel styling path after adjacent
product sections moved to the owned design system.

## Affected modules

- `components/product/ProductScreenContainer.tsx`
- `modules/product/components/ProductCouponDiscountInfo.tsx`
- `components/product/__tests__/ProductScreenContainer.test.tsx`

## Solution strategy

- Use the owned `Box` composition for product container direction, spacing, and
  background.
- Use the owned `Text` semantic caption and muted color for coupon copy.
- Add one composition test that renders the coupon message through the product
  container.

## Side effects

The two migrated files no longer contribute NativeWind classes. No route, API,
dependency, or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks and the existing host
network boundary.
