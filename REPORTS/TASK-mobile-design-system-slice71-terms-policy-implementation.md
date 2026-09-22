# Mobile design-system Slice 71 — Terms and policy screen

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice71-terms-policy`
Feature commit: `935ae5d`
Story branch: `mobile-design-system/main`
Story merge: `e11970c`

## Problem statement

`TermsPolicyScreen` still used NativeWind classes, `TouchableOpacity`, and
direct native text/view styling for its data-driven tabs and content panel.

## Confirmed facts

- The screen keeps one active terms or privacy item in local state.
- Selecting a tab updates the active content shown below the tabs.

## Assumptions

Owned layout, text, theme, and native pressable contracts preserve the existing
tab behavior and content mapping.

## Root cause analysis

The settings screen predated the design-system boundary and encoded its tab
layout, colors, spacing, and typography in utility classes.

## Affected modules

- `modules/account/components/settings/TermsPolicyScreen.tsx`
- `modules/account/components/settings/__tests__/TermsPolicyScreen.test.tsx`

## Solution strategy

Use owned `PageContent`, `Box`, and `Text` boundaries, theme-driven tab colors,
typed native styles, accessible tab state, and focused switching coverage.

## Side effects

No policy data, tab IDs, or active-content selection semantics changed.

## Verification steps

See the paired verification report.
