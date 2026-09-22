# Mobile design-system Slice 12 — implementation

## Problem statement

The shared `ScreenHeader` was a NativeWind and raw React Native composition
used across public, private, cart, account, and authentication surfaces. Its
presentation concerns were not owned by the design-system layer.

## Scope

- Add a reusable token-backed `AppBar` composition.
- Route `ScreenHeader` through `AppBar` while preserving router back behavior.
- Migrate the customized flash-deal and account-header callers to explicit
  design-system style props.
- Add focused title and back-interaction coverage.

## Boundaries

- No route path, navigation destination, authentication, or API contract
  changed.
- Existing `ScreenHeader` callers continue using the adapter contract.
- Remaining NativeWind call sites stay for later bounded migrations.

