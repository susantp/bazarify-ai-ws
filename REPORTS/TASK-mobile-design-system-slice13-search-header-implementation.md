# Mobile design-system Slice 13 — implementation

## Problem statement

The shared `NormalTopBar` used raw React Native and NativeWind layout for both
search routes. Search input styling, back navigation, and the action region did
not have an owned cross-platform design-system composition.

## Scope

- Add a reusable token-backed `SearchAppBar` composition.
- Route `NormalTopBar` through the new composition.
- Preserve query value changes, submit handling, back navigation, and existing
  top-bar actions.
- Add focused input and back-interaction coverage.

## Boundaries

- No route, search API, query-state, or authentication contract changed.
- Existing `TopBarIcons` remains the action-slot implementation for this slice.
- Remaining NativeWind call sites stay for later bounded migrations.

