# Mobile design-system Slice 112 — DeliveryAddressPicker implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

`DeliveryAddressPicker` was a remaining direct/native presentation boundary in
the mobile design-system migration. Its address states and actions needed to use
owned design-system primitives without changing address, map, or navigation
behavior.

## Confirmed facts

- The component owns empty-address actions, saved-address selection, map
  location selection, and loading feedback.
- It uses protected navigation for unauthenticated address creation.
- The story branch before this slice was `6a72e93`.

## Assumptions

- Native `Pressable`, `FlatList`, and `ActivityIndicator` remain appropriate
  behavior boundaries.
- Existing location, map, toast, and atom contracts remain authoritative.

## Root cause analysis

The component mixed direct layout/text presentation and hardcoded colors with
the owned design-system contracts.

## Affected modules

- `modules/user/components/DeliveryAddressPicker.tsx`
- `modules/user/components/__tests__/DeliveryAddressPicker.test.tsx`

## Solution strategy

Use owned `Box`, `Text`, and `useBazarifyTheme` contracts for layout, typography,
colors, spacing, and radii. Keep native interaction and list controls in place,
and add a focused empty-state regression test.

## Side effects

No API, atom, route, location, or map behavior changed. The component now reads
presentation values from the Bazarify theme.

## Verification steps

Focused DeliveryAddressPicker Jest, TypeScript, touched-file Prettier, and
`git diff --check` passed. Touched-file ESLint is blocked by the known ESLint
9/AJV `missingRefs`/`defaultMeta` crash.
