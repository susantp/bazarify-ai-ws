# Mobile design-system Slice 63 — Polygon button

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice63-polygon-button`
Feature commit: `edc1255`
Story branch: `mobile-design-system/main`
Story merge: `bbe3f04`

## Problem statement

The reusable polygon CTA still depended on NativeWind, a direct touchable, and
utility-styled text. One guest-auth caller also supplied utility spacing.

## Confirmed facts

- The control renders an SVG polygon, a label, and a disabled visual state.
- Existing callers provide measured dimensions, color, side orientation, and
  press callbacks.

## Assumptions

Native styles, owned typography/theme, and `Pressable` preserve the control’s
geometry and interaction boundary.

## Root cause analysis

The control predated the design-system boundary and encoded interaction,
alignment, padding, and text styling through NativeWind.

## Affected modules

- `components/common/PolygonButton.tsx`
- `components/common/__tests__/PolygonButton.test.tsx`
- `modules/auth/screens/GuestAccountLandingScreen.tsx`

## Solution strategy

Use native styles for alignment and SVG positioning, owned Text/theme for
labels and disabled color, and convert the existing caller spacing to a typed
style prop.

## Side effects

No polygon geometry, disabled semantics, navigation, or callback behavior
changed.

## Verification steps

See the paired verification report.
