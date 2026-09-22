# Mobile design-system Slice 10 — implementation

## Problem statement

The Messages center route duplicated banner markup and used NativeWind layout
and color classes directly. Its action definitions also carried styling class
names and pre-colored icon nodes, which prevented the owned design-system
tokens from being the presentation authority.

## Scope

- Add a reusable `MessageTimeline` for mixed activity and promotion items.
- Move Messages center content into dedicated timeline data.
- Migrate `MessageBanner` and `MessageAction` to owned token-backed
  primitives.
- Keep action navigation, message content, and route paths unchanged.
- Add focused mixed-timeline coverage and update the existing feed fixture to
  provide the required theme boundary.

## Boundaries

- No API, authentication, route, or data-fetching contract changed.
- `MessageFeed` remains available for the dedicated activity and promotion
  routes from Slice 9.
- Remaining NativeWind call sites stay for later bounded migrations.

