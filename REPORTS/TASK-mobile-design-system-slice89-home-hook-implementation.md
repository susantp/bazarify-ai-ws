# Mobile design-system Slice 89 — home hook implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice89-home-hook`
Feature commit: `7a635ad`
Story branch: `mobile-design-system/main`
Story merge: `cfa527a`

## Problem statement

The home hook still used legacy `ThemedText` for its loading card and retained
a dead commented-out NativeWind ad-card sample in the cart hook.

## Confirmed facts

- Home query orchestration and refresh behavior are owned by the existing hook.
- The hook returns a data-driven `CARDS` collection consumed by `HomeScreen`.
- The cart sample block was commented out and had no runtime behavior.

## Assumptions

Replacing the loading label with owned `Text` and deleting dead sample code
preserves runtime behavior while removing styling residue.

## Root cause analysis

The home hook predates the owned design-system boundary and the cart hook kept a
historical, non-executable NativeWind example after its live migration.

## Affected modules

- `modules/home/hooks/useHomeScreenHook.tsx`
- `modules/home/hooks/__tests__/useHomeScreenHook.test.tsx`
- `modules/cart/hooks/useCartCardsHook.tsx`

## Solution strategy

Use the owned `Text` primitive for the loading card, delete the dead comment,
and cover the loading-card contract with a focused React Query-mocked hook test.

## Side effects

No query keys, refresh behavior, slider mapping, card selection, or cart runtime
behavior changed. The audited NativeWind file count drops from 26 to 24.

## Verification steps

See the paired verification report.
