# Mobile ExpoMaps runtime repair — implementation

## Problem statement

`MapView` statically imported `expo-maps`. Expo Go and development clients
without the native module throw during module evaluation, producing the
Android red screen before the checkout address UI can render.

## Scope

- Add a guarded runtime loader for the optional native module.
- Convert consumer-only map imports to type-only imports.
- Render the existing design-system `EmptyState` when the native map is
  unavailable, while preserving address search and confirmation controls.
- Add absence and rendered-fallback tests.
- Discard the explicitly authorized unrelated package, lockfile, and Android
  build-script edits before committing.

## Boundaries

- Native clients that contain ExpoMaps continue to render `GoogleMaps.View`.
- No dependency upgrade or new map library was introduced.
- No route, API, auth, or data-fetching contract changed.
