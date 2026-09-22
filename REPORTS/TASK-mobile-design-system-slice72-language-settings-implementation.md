# Mobile design-system Slice 72 — Language settings

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice72-language-settings`
Feature commit: `b21bb76`
Story branch: `mobile-design-system/main`
Story merge: `aa302b4`

## Problem statement

The language settings list still used NativeWind classes, direct native
image/text/view styling, and a legacy color constant.

## Confirmed facts

- Language rows come from the shared Jotai language atom.
- Changing one switch updates the selected language and inverts the other
  choices so one language remains default.

## Assumptions

Owned primitives, image, and theme contracts preserve the list behavior and
provide consistent cross-platform row styling.

## Root cause analysis

The screen predated the design-system boundary and encoded layout, colors,
typography, and media presentation in utility classes or direct primitives.

## Affected modules

- `modules/account/components/settings/languageScreen.tsx`
- `modules/account/components/settings/__tests__/LanguageSettingScreen.test.tsx`

## Solution strategy

Use owned `PageContent`, `Box`, `Text`, and `Image` boundaries, move layout to
typed styles, use theme colors for switches and dividers, and add focused
coverage for the one-default-language behavior.

## Side effects

No language IDs, labels, images, or atom update semantics changed.

## Verification steps

See the paired verification report.
