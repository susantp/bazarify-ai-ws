# Mobile design-system Slice 70 — FAQ screen

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice70-faq-screen`
Feature commit: `6d21414`
Story branch: `mobile-design-system/main`
Story merge: `59be281`

## Problem statement

`FaqScreen` still used NativeWind classes, direct native text/view styling, and
hardcoded icon color for its data-driven accordion.

## Confirmed facts

- FAQ cards are generated from `FaqList` and toggle by item ID.
- The active answer and chevron direction are derived from each item’s active
  state.

## Assumptions

Owned primitives and theme tokens preserve the accordion’s layout and text
hierarchy while keeping the existing local state behavior.

## Root cause analysis

The screen predated the design-system boundary and encoded spacing, borders,
typography, and icon colors in utility classes or literals.

## Affected modules

- `modules/account/components/settings/FaqScreen.tsx`
- `modules/account/components/settings/__tests__/FaqScreen.test.tsx`

## Solution strategy

Render the page with owned `PageContent`, `Box`, `Text`, and `Icon` contracts,
move layout into typed styles, use theme colors, and add focused accordion
state coverage.

## Side effects

No FAQ source data, toggle semantics, or answer content changed.

## Verification steps

See the paired verification report.
