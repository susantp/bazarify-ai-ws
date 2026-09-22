# Mobile design-system Slice 46 — Order tracking visuals

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice46-order-tracking`
Feature commit: `317bdfc`
Story branch: `mobile-design-system/main`
Story merge: `2fe0b6f`

## Problem statement

`TimelineItem` and `DeliveryMileStones` retained NativeWind status styling in
the account order-tracking surface.

## Confirmed facts

- Timeline status, description, date, and active state are supplied by the
  existing tracking item contract.
- Delivery milestones use the existing backend status normalization and four
  labels: Processing, Packed, Shipped, and Delivered.

## Assumptions

The existing status mapping and icon sequence can be rendered through owned
layout, typography, icon, and theme contracts without changing tracking data.

## Root cause analysis

Order tracking visuals predated the owned design-system boundary and encoded
active/inactive colors, spacing, and milestone layout in NativeWind classes.

## Affected modules

- `components/account/order/TimelineItem.tsx`
- `components/account/order/DeliveryMileStones.tsx`
- `components/account/order/__tests__/OrderTrackingVisuals.test.tsx`

## Solution strategy

Use owned `Box`, `Text`, and `Icon` contracts; make milestone rendering
data-driven; and retain the existing status normalization with an own-property
lookup.

## Side effects

No order API, status semantics, route, or native-module behavior changed.

## Verification steps

See the paired verification report.
