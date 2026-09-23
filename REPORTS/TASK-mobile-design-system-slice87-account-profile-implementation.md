# Mobile design-system Slice 87 — AccountProfileScreen implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice87-account-profile`
Feature commit: `13e94b8`
Story branch: `mobile-design-system/main`
Story merge: `e924d4d`

## Problem statement

`AccountProfileScreen` still encoded its scroll surface, recent-order cards,
earn action, spacing, typography, and colors in NativeWind classes and direct
native controls.

## Confirmed facts

- Order data and refresh state come from the existing `useOrder` hook.
- Recent orders route to `/account/order/[id]` with the encoded order UUID or
  order number.
- The earn action opens the existing vendor registration URL.

## Assumptions

Owned primitives and accessible `Pressable` controls preserve the existing
profile, order, refresh, and external-link behavior.

## Root cause analysis

The screen predates the owned design-system boundary and mixed direct native
controls with utility classes for both display and interaction surfaces.

## Affected modules

- `modules/account/screens/AccountProfileScreen.tsx`
- `modules/account/screens/__tests__/AccountProfileScreen.test.tsx`

## Solution strategy

Use theme-backed `Box` and `Text` layout, an owned `Icon` adapter for the
currency action, and accessible native `Pressable` cards/actions with typed
styles. Cover recent-order navigation and the earn external link in a focused
screen test.

## Side effects

No order query, refresh behavior, route payload, status handoff, or external URL
changed. The remaining audited NativeWind file count drops from 27 to 26.

## Verification steps

See the paired verification report.
