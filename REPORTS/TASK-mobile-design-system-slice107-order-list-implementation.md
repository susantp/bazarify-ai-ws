# Mobile design-system Slice 107 — order list implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice107-order-list`
Feature commit: `27f34ca`
Story branch: `mobile-design-system/main`
Story merge: `40d92a4`

## Problem statement

The order-list route still used a NativeWind content wrapper, scroll-view
class, status-chip classes, and direct native order-card styling.

## Confirmed facts

- Status groups, selection, refresh, and filtered orders come from existing
  hooks and utilities.
- Status chips navigate through the existing router payload.
- Order cards navigate using the existing UUID/order-number fallback.

## Assumptions

Replacing route-local presentation with owned contracts preserves status
selection, refresh, filtering, and navigation.

## Root cause analysis

The route retained NativeWind presentation after the order status and data
selection logic had already been extracted into reusable hooks.

## Affected modules

- `app/(private)/(tabs)/account/order/index.tsx`
- `app/(private)/(tabs)/account/order/__tests__/orderList.test.tsx`

## Solution strategy

Use themed `PageContent`, `Box`, `Text`, and native `Pressable`/scroll styles
for status chips, empty state, and order cards. Preserve hook projections,
refresh control, route payloads, and date/status formatting.

## Side effects

No status selection, refresh, order filtering, card routing, or formatting
behavior changed. The audited NativeWind file count drops from 7 to 6.

## Verification steps

See the paired verification report.
