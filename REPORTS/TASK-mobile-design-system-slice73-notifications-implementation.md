# Mobile design-system Slice 73 — Notification settings

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice73-notifications`
Feature commit: `8d53b33`
Story branch: `mobile-design-system/main`
Story merge: `418624d`

## Problem statement

Notification settings still used NativeWind classes, direct native
text/view styling, and a legacy color constant.

## Confirmed facts

- Rows come from the shared notification settings data list.
- Each switch updates only the matching notification’s active value.

## Assumptions

Owned layout, text, theme, and native switch boundaries preserve the existing
preference behavior and row hierarchy.

## Root cause analysis

The screen predated the design-system boundary and encoded spacing, borders,
typography, and colors in utility classes or direct primitives.

## Affected modules

- `modules/account/components/settings/notificationsSetting.tsx`
- `modules/account/components/settings/__tests__/NotificationSettingScreen.test.tsx`

## Solution strategy

Use owned `PageContent`, `Box`, and `Text` contracts, theme-driven switch and
divider colors, typed row styles, and focused toggle coverage.

## Side effects

No notification IDs, labels, helper text, or update semantics changed.

## Verification steps

See the paired verification report.
