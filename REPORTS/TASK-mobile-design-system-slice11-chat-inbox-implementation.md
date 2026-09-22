# Mobile design-system Slice 11 — implementation

## Problem statement

The private Chat inbox kept its data in the route and duplicated layout with
NativeWind classes and raw React Native primitives. The screen had no reusable
typed list contract for future chat data or item selection.

## Scope

- Add reusable `ChatList` and typed `ChatListItemData` contracts.
- Move the current Dell and Apple entries into dedicated chat data.
- Migrate the inbox route to `PageContent` and owned design-system controls.
- Preserve route paths, displayed content, and optional item selection.
- Add focused rendering and interaction coverage.

## Boundaries

- No API, authentication, route, or data-fetching contract changed.
- No chat backend behavior was introduced; this remains the existing local
  presentation boundary.
- Remaining NativeWind call sites stay for later bounded migrations.

