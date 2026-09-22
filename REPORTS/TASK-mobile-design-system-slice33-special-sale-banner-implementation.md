# Mobile design-system Slice 33 — Special-sale banner implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice33-special-sale-banner`
Feature commit: `0b6106a`
Story branch: `mobile-design-system/main`
Story merge: `9ad0671`

## Problem statement

The special-sale banner still used raw views and a legacy `StyledText` adapter,
with layout and colors outside the owned design-system boundary.

## Confirmed facts

- The component is data-driven from an optional `specialSale` payload.
- Flat and percentage discount calculations, price fallback, and countdown
  formatting are existing behavior.

## Assumptions

- Owned primary and inverted-text tokens are the canonical banner colors.
- The existing null return when no sale is present remains required.

## Root cause analysis

The banner retained a parallel styling path and duplicated price presentation
responsibility instead of using the owned typography/layout contracts.

## Affected modules

- `components/product/SpecialSaleBanner.tsx`
- `components/product/__tests__/SpecialSaleBanner.test.tsx`

## Solution strategy

- Replace raw wrappers with `Box` composition and semantic width/layout styles.
- Replace `StyledText` with owned `Text` variants and colors.
- Centralize the discounted-price calculation without changing its branches.
- Add coverage for sale name, calculated price, and discount label.

## Side effects

The banner no longer contributes NativeWind classes. No route, API, dependency,
or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks.
