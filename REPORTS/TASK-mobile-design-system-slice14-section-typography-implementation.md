# Mobile design-system Slice 14 — implementation

## Problem statement

Shared `SectionHeader` and `PageTitle` components still used NativeWind and raw
React Native text/layout primitives. They were reused across domain screens but
did not consume the owned design-system typography and spacing contracts.

## Scope

- Route `SectionHeader` through owned `Box` and `Text` primitives.
- Preserve its optional Expo Router “See More” link and title behavior.
- Route `PageTitle` through the owned display typography contract.
- Add focused shared typography rendering coverage.

## Boundaries

- No route, link destination, API, or authentication contract changed.
- Font-family choices remain explicit compatibility styles at the typography
  edge.
- Remaining NativeWind call sites stay for later bounded migrations.

