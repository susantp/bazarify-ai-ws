# Mobile design-system Slice 91 — guest account implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice91-guest-account`
Feature commit: `3b3b04e`
Story branch: `mobile-design-system/main`
Story merge: `faff8d6`

## Problem statement

`GuestAccountLandingScreen` still encoded its auth actions, guest-menu rows,
spacing, borders, and typography with NativeWind classes and direct native
touchables/views.

## Confirmed facts

- Login and register route handlers are `/auth/login` and `/auth/register`.
- `PolygonButton` owns its measured button dimensions and callback boundary.
- Guest-menu entries are data-driven from `guestMenu`.

## Assumptions

Owned primitives and accessible `Pressable` rows preserve the existing auth and
guest navigation behavior.

## Root cause analysis

The guest landing screen predated the owned design-system boundary and mixed
utility classes with direct native controls around the existing button adapter.

## Affected modules

- `modules/auth/screens/GuestAccountLandingScreen.tsx`
- `modules/auth/screens/__tests__/GuestAccountLandingScreen.test.tsx`

## Solution strategy

Use `Box` for auth/menu layout, `Text` for copy, theme colors for the existing
button palette and borders, and accessible `Pressable` rows. Cover route
visibility and the data-driven support menu entry with a focused test.

## Side effects

No guest menu data, route, button measurement, or auth behavior changed. The
audited NativeWind file count drops from 23 to 22.

## Verification steps

See the paired verification report.
