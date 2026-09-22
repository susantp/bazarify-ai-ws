# Mobile design-system Slice 42 — Full width action button

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice42-full-width-action`
Feature commit: `3ba775a`
Story branch: `mobile-design-system/main`
Story merge: `202c1fa`

## Problem statement

`FullWidthActionBtn` remained a shared NativeWind action used by login,
registration, and password-reset screens.

## Confirmed facts

- The component's public callback, label, and disabled props are used by four
  auth screens.
- Disabled submission state must prevent presses while retaining the label.

## Assumptions

The existing full-width, pill-shaped primary action can be represented with
the owned theme and native style contracts without changing screen behavior.

## Root cause analysis

The shared action predated the design-system boundary and encoded layout,
color, typography, and disabled opacity in NativeWind classes.

## Affected modules

- `components/account/FullWidthActionBtn.tsx`
- `components/account/__tests__/FullWidthActionBtn.test.tsx`

## Solution strategy

Use owned `Box` and `Text` primitives with a native `Pressable`, theme primary
colors, stable accessibility metadata, and the existing public props.

## Side effects

No screen, navigation, API, or native-module contract changed.

## Verification steps

See the paired verification report.
