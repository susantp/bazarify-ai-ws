# Mobile design-system Slice 86 — settings rows implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice86-settings-screen`
Feature commit: `af7fb1c`
Story branch: `mobile-design-system/main`
Story merge: `9189d19`

## Problem statement

The settings hook still rendered rows with NativeWind classes and direct
`TouchableOpacity`, `View`, `Text`, and image styling.

## Confirmed facts

- The hook owns logout state and returns the `renderSettingItem` callback used
  by the settings `FlatList`.
- Presses route to `/account/setting/{item.id}`.
- The language row previews the first projected default language image.

## Assumptions

Typed native styles, owned primitives, and accessible `Pressable` preserve the
existing row geometry and route behavior.

## Root cause analysis

The settings list predates the owned design-system boundary and encoded border,
spacing, typography, and image layout in utility classes and native controls.

## Affected modules

- `modules/account/hooks/settings/useSettingScreen.tsx`
- `modules/account/hooks/settings/__tests__/useSettingScreen.test.tsx`

## Solution strategy

Use `Pressable` for the row interaction, `Box` for the language row layout,
`Text` and `Image` for owned display contracts, and theme-aware typed styles for
the divider, spacing, and pressed state. Cover route dispatch with a focused
hook harness test.

## Side effects

No logout behavior, language atom projection, setting identifiers, route shape,
or settings data changed. The remaining audited NativeWind file count drops
from 28 to 27.

## Verification steps

See the paired verification report.
