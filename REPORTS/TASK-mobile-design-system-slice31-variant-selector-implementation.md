# Mobile design-system Slice 31 — Variant selector implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice31-variant-selector`
Feature commit: `d70e487`
Story branch: `mobile-design-system/main`
Story merge: `b0a4fcb`

## Problem statement

The product variant selector still used NativeWind layout, raw image/text
primitives, and touchable controls. Its color styling was assembled as dynamic
class names rather than an owned component contract.

## Confirmed facts

- `ProductVariantSelector` is rendered by the product detail route when
  customer selection is required.
- The callback must not run for unavailable or zero-stock variants.
- Variant image lookup already belongs to the existing product utility.

## Assumptions

- The existing variant name prefix is the intended data-driven swatch color.
- Theme border and danger tokens are the canonical semantic replacements for
  the old gray/red classes.

## Root cause analysis

Selection behavior and presentation were coupled to a second styling system,
making the active product control inconsistent with the owned design system.

## Affected modules

- `modules/product/components/ProductVariantSelector.tsx`
- `modules/product/components/__tests__/ProductVariantSelector.test.tsx`

## Solution strategy

- Use owned `Box` and `Text` for the selector layout and option label.
- Use owned `Image` for circular variant imagery.
- Use accessible `Pressable` controls with theme-backed selected/disabled
  styles and the existing callback guard.
- Keep the variant image utility and callback payload unchanged.

## Side effects

The selector no longer contributes NativeWind classes. No API, route,
dependency, or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks and the existing host
network boundary.
