# Mobile design-system Slice 69 — Address list

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice69-address-list`
Feature commit: `562cfe8`
Story branch: `mobile-design-system/main`
Story merge: `6c27afa`

## Problem statement

`AddressListComponent` still used NativeWind utility classes, direct native
text/view styling, and a legacy color constant for an address settings list.

## Confirmed facts

- Address rows are rendered from the supplied address collection.
- The switch callback must receive the same address with only `is_default`
  changed, and the edit link must preserve the UUID route parameter.

## Assumptions

Owned `Box` and `Text` contracts plus theme colors preserve the layout and
cross-platform visual behavior while keeping the routing edge in Expo Router.

## Root cause analysis

The settings list predated the owned design-system boundary and encoded row
layout, typography, colors, and spacing in utility classes.

## Affected modules

- `modules/account/components/settings/AddressListComponent.tsx`
- `modules/account/components/settings/__tests__/AddressListComponent.test.tsx`

## Solution strategy

Move row layout into typed native styles, route text and colors through owned
contracts and theme tokens, and add focused coverage for summary rendering and
switch payload behavior.

## Side effects

No address update semantics, route shape, or list data contract changed.

## Verification steps

See the paired verification report.
