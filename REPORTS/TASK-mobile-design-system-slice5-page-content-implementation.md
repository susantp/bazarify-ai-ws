# Mobile design-system Slice 5 — implementation

## Problem statement

Content surfaces still used a legacy wrapper that owned flex and a hardcoded
white background. That left page content outside the typed design-system
contract.

## Scope

- Add the reusable `PageContent` composition under the design-system boundary.
- Route `ContentWrapper` through `PageContent` for flex and background ownership.
- Preserve existing className layout callers inside the compatibility adapter.
- Add a focused content composition contract test.

## Boundaries

- No route rewrites, API/auth changes, or NativeWind removal.
- Existing className layout recipes remain supported as an incremental bridge.
- Host dependency/build-script edits are excluded from the feature commit.
