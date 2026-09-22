# Mobile design-system Slice 43 — Account header

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice43-account-header`
Feature commit: `9c9ff63`
Story branch: `mobile-design-system/main`
Story merge: `03e1b12`

## Problem statement

`AccountHeader` retained NativeWind layout and a direct touchable settings
action around an already-owned `ScreenHeader`.

## Confirmed facts

- The header is used by the account profile screen.
- The settings action navigates to `/account/setting`.
- The title remains non-interactive and is rendered by `ScreenHeader`.

## Assumptions

The existing two-column header layout can be represented with owned `Box`,
`Icon`, theme, and native `Pressable` contracts without changing navigation.

## Root cause analysis

This account-specific composition had not yet been moved from NativeWind to the
owned design-system boundary.

## Affected modules

- `components/account/AccountHeader.tsx`
- `components/account/__tests__/AccountHeader.test.tsx`

## Solution strategy

Use a token-backed `Box` shell and native settings `Pressable`, with the
existing `ScreenHeader` title and route destination preserved.

## Side effects

The settings control now has a stable accessibility role and label. No API,
route, or native-module behavior changed.

## Verification steps

See the paired verification report.
