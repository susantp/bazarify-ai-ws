# Mobile design-system Slice 74 — Permission settings

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice74-permissions`
Feature commit: `8f2c23a`
Story branch: `mobile-design-system/main`
Story merge: `f6b2c45`

## Problem statement

Permission settings still used NativeWind classes, direct native text/view
styling, and a legacy color constant.

## Confirmed facts

- Permission rows come from the shared permission settings list.
- Each switch updates only the matching permission’s active value.

## Assumptions

Owned layout, text, theme, and native switch boundaries preserve the existing
permission behavior and row hierarchy.

## Root cause analysis

The screen predated the design-system boundary and encoded spacing, borders,
typography, and colors in utility classes or direct primitives.

## Affected modules

- `modules/account/components/settings/permissionSetting.tsx`
- `modules/account/components/settings/__tests__/PermissionSettingScreen.test.tsx`

## Solution strategy

Use owned `PageContent`, `Box`, and `Text` contracts, theme-driven switch and
divider colors, typed row styles, and focused toggle coverage.

## Side effects

No permission IDs, labels, or update semantics changed.

## Verification steps

See the paired verification report.
