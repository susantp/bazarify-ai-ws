# Mobile design-system Slice 32 — Free-delivery badge implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice32-free-delivery-badge`
Feature commit: `2a7b539`
Story branch: `mobile-design-system/main`
Story merge: `247d834`

## Problem statement

The active product-card free-delivery badge still used NativeWind wrappers,
raw text/icon colors, and a separate color constant while its parent card had
already moved to owned design-system contracts.

## Confirmed facts

- `PolygonFreeDelivery` is rendered by `ProductCard` when the item advertises
  free delivery.
- Its SVG polygon depends on the measured badge width and height.

## Assumptions

- The theme primary color and inverted text color are the canonical badge
  colors.
- The existing SVG polygon remains a local visual asset boundary.

## Root cause analysis

The badge retained a parallel styling path inside an otherwise migrated product
card.

## Affected modules

- `modules/product/components/PolygonFreeDelivery.tsx`
- `modules/product/components/__tests__/PolygonFreeDelivery.test.tsx`

## Solution strategy

- Replace layout wrappers with owned `Box` contracts.
- Route the truck icon through `Icon` and theme colors.
- Use owned `Text` for the uppercase badge label.
- Preserve SVG points, measurement callback, and rendered copy.

## Side effects

The badge no longer contributes NativeWind classes. No product-card data,
navigation, API, dependency, or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks and the existing host
network boundary.
