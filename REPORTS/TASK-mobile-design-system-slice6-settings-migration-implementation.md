# Mobile design-system Slice 6 — implementation

## Problem statement

The account settings screen still owned its logout action and text styling
through raw React Native primitives and NativeWind recipes.

## Scope

- Use the owned `PageContent` composition for the settings content surface.
- Use the owned `Button` for the logout action and loading/disabled contract.
- Preserve settings data, item rendering, navigation, and logout hook behavior.

## Boundaries

- One route only; no broad NativeWind migration.
- No API, auth, or data-fetching changes.
- Host dependency/build-script edits are excluded.
