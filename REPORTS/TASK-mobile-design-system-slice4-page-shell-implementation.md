# Mobile design-system Slice 4 — implementation

## Problem statement

Safe-area and gesture-root setup lived in a legacy wrapper with a hardcoded
surface color. That prevented the owned design system from controlling page
surfaces and left future screens to repeat the setup.

## Scope

- Add a reusable `PageShell` composition under the design-system boundary.
- Keep gesture-root and safe-area ownership in one composition.
- Resolve page and content surfaces through typed theme color tokens.
- Adapt `SafeAreaWrapper` to delegate to `PageShell` while preserving existing
  children and `className` callers.
- Add a focused composition contract test.

## Boundaries

- No route rewrites, API/auth changes, or data fetching changes.
- Existing NativeWind className callers remain supported by the compatibility
  adapter; removal is a later migration slice.
- Native runtime behavior is unchanged; test-only mocks cover native providers.
