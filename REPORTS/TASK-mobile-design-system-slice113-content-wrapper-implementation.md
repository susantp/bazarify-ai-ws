# Mobile design-system Slice 113 — ContentWrapper implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

`components/common/ContentWrapper.tsx` was the final source file using the
NativeWind `className` contract. All live callers had already been migrated,
so the shared wrapper could be completed without retaining a compatibility
shim.

## Confirmed facts

- No live source caller passed `className` to `ContentWrapper`.
- The wrapper's `styles` prop is used by an existing guest account screen.
- The story branch before this slice was `d2784af`.

## Assumptions

- `Box` defaults to a column layout, matching the removed `flex-col` class.
- `PageContent` remains the owner of the outer content spacing and receives
  the existing `styles` prop unchanged.

## Root cause analysis

The shared wrapper retained the last NativeWind helper import and a direct
native `View` presentation boundary after all consumers had moved to owned
design-system primitives.

## Affected modules

- `components/common/ContentWrapper.tsx`
- `components/common/__tests__/ContentWrapper.test.tsx`

## Solution strategy

Remove the `className` API and `tailwindHelper` import. Render children through
owned `Box flex={1}` inside the existing `PageContent`, and add a focused
render regression test under the common component test directory.

## Side effects

No route, content, spacing API, or behavior changes. This removes the final
NativeWind dependency from the story inventory.

## Verification steps

Focused ContentWrapper Jest, TypeScript, touched-file Prettier, and
`git diff --check` passed. The final `className` inventory and live caller audit
are empty. Touched-file ESLint is blocked by the known ESLint 9/AJV crash.
