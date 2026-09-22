# Mobile design-system Slice 16 — implementation

## Problem statement

Core loading and error adapters still used NativeWind, legacy themed text,
raw activity indicators, and hardcoded palette values instead of the owned
feedback contracts.

## Scope

- Route `FetchingErrorComponent` through the owned `ErrorState`.
- Route `ThemedLoader` through the owned `Loader`.
- Extend `Loader` with an explicit size contract to preserve the existing large
  loader presentation.
- Add focused compatibility coverage.

## Boundaries

- No data-fetching, API, navigation, or error-message contract changed.
- Remaining NativeWind feedback/domain surfaces stay for later slices.

