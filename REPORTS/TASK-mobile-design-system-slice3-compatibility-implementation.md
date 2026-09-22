# Mobile design-system Slice 3 — implementation

## Problem statement

The app's legacy `ThemedText` and `ThemedView` components were still their own
styling authority even after the owned Bazarify design-system primitives were
available. That left existing screens with a split typography and surface
contract.

## Scope

- Route `ThemedText` through the owned `Text` primitive while preserving its
  public `type`, color override, and native `TextProps` contract.
- Route `ThemedView` through the owned `Box` primitive while preserving custom
  light/dark color overrides and native `ViewProps`.
- Add semantic compact typography tokens that preserve the legacy metrics.
- Add focused compatibility tests.

## Boundaries

- No route, API, auth, data-fetching, or NativeWind call-site changes.
- No router-aware header or page migration in this slice.
- The host's unrelated `package.json` and
  `scripts/android-build-steps-dev.sh` edits are excluded.

## Result

The compatibility layer now delegates token ownership to the design system,
while callers can migrate incrementally without a route-wide rewrite.
