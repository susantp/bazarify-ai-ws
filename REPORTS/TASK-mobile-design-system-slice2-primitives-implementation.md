# Mobile design-system Slice 2 — implementation

## Problem statement

Slice 1 established Bazarify tokens and a theme provider, but screens still had
no shared typed primitives for layout, text, controls, feedback, media, or
safe-area surfaces.

## Confirmed facts

- The implementation branch starts from `mobile-design-system/main` at
  `68a04a9`.
- The mobile app uses Expo SDK 54, React Native 0.81, and React Native Web.
- Existing NativeWind call sites remain outside this bounded slice.

## Assumptions

- Primitive contracts can be introduced without migrating existing screens;
  migration remains a later slice.
- Expo Image is the existing cross-platform image implementation.

## Root cause analysis

Reusable UI responsibilities were spread across screen and domain components,
so new surfaces would otherwise repeat styling and interaction decisions.

## Affected modules

- `components/design-system/theme/tokens.ts`
- `components/design-system/primitives/*`
- `components/design-system/controls/*`
- `components/design-system/feedback/*`
- `components/design-system/media/{icon,image}.tsx`
- `components/design-system/__tests__/design-system-contracts.test.tsx`
- `components/design-system/index.ts`

## Solution strategy

Extend the owned theme with control and icon dimensions. Add typed,
React-Native/Web-compatible contracts with cohesive ownership boundaries:
layout/text primitives under `primitives`, behavior-heavy form controls under
`controls`, feedback states under `feedback`, and media/icon adapters under
`media`. Export them through the design-system boundary while keeping controls
free of screen or data-fetching concerns.

## Side effects

- No routes, API contracts, auth/session ownership, or NativeWind configuration
  changed.
- The existing `design-system/media` barrel continues to export only Carousel;
  new Image/Icon adapters are exposed through the owned root boundary so the
  current Android module graph is not widened before migration consumes them.
- The new primitives are additive; existing screens retain their current
  behavior until a later migration slice consumes them.

## Verification steps

- TypeScript, focused primitive tests, Prettier, and diff checks run after the
  cohesion reorganization and before the Verification Gate.
