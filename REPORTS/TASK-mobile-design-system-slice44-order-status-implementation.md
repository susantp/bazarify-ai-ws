# Mobile design-system Slice 44 — Profile order status

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice44-order-status`
Feature commit: `af0f09a`
Story branch: `mobile-design-system/main`
Story merge: `1e17c75`

## Problem statement

`OrderStatus` retained NativeWind layout and a React Native Paper badge for the
account profile's metadata-driven order status strip.

## Confirmed facts

- The component previews statuses through the existing
  `getProfileOrderStatusPreview` selector.
- Aggregate counts may be keyed by one status or a status array.
- Each card and the View all action have existing callbacks.

## Assumptions

The existing strip can use owned primitives and a theme-backed badge without
changing the order-status data contract or callback semantics.

## Root cause analysis

The profile status surface predated the owned design-system boundary and mixed
NativeWind classes with a Paper badge.

## Affected modules

- `components/account/profile/OrderStatus.tsx`
- `components/account/profile/__tests__/OrderStatus.test.tsx`

## Solution strategy

Use owned `Box` and `Text` primitives with native `Pressable` cards, theme
colors, and a compact owned count badge while preserving the selector and
aggregate calculation.

## Side effects

Status controls now expose stable accessibility labels. No order API, route,
status mapping, or dependency contract changed.

## Verification steps

See the paired verification report.
