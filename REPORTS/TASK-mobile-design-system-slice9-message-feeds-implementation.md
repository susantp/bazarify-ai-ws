# Mobile design-system Slice 9 — implementation

## Problem statement

Activities and promotions duplicated the same six-banner layout, differing only
in feed type and data. That kept content definitions inside route markup and
made the domain UI harder to extend.

## Scope

- Add a reusable `MessageFeed` component with a typed item contract.
- Move activity and promotion content into dedicated feed data.
- Migrate both routes to the shared feed contract.
- Preserve existing `MessageBanner` visuals and behavior.
- Add focused coverage for data-driven rendering.

## Boundaries

- No route path, API, authentication, or data-fetching contract changed.
- Existing NativeWind styling inside `MessageBanner` remains for a later
  bounded migration slice.

