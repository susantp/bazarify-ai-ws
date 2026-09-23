# Mobile design-system Slice 109 — home route implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice109-home`
Feature commit: `fb57be2`
Story branch: `mobile-design-system/main`
Story merge: `d1e2e33`

## Problem statement

The public home route still used a NativeWind popup wrapper and direct native
image styling, plus a legacy themed-text empty state and dead update-modal
comment.

## Confirmed facts

- Home cards, refresh, location, and popup visibility come from existing hooks
  and atoms.
- The popup artwork is a route-local asset and the update modal comment was
  not rendered.
- The empty child-category message is shown when the home query is not loading
  and no cards exist.

## Assumptions

Replacing the local empty state and popup presentation preserves home data,
refresh, location, and modal behavior.

## Root cause analysis

This route retained a small NativeWind residue after its home data and shared
surfaces had moved to reusable modules.

## Affected modules

- `app/(public)/(tabs)/index.tsx`
- `app/(public)/(tabs)/__tests__/home.test.tsx`

## Solution strategy

Use owned `Text` and `Image` contracts with native animated styles for the
empty state and popup, remove the dead update-modal comment, and preserve
existing card, location, refresh, and popup atom contracts.

## Side effects

No home query, card, refresh, location, popup, or route behavior changed. The
audited NativeWind file count drops from 5 to 4.

## Verification steps

See the paired verification report.
