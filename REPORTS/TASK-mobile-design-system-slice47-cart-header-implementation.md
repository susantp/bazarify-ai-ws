# Mobile design-system Slice 47 — Cart header

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice47-cart-header`
Feature commit: `ccd4dc9`
Story branch: `mobile-design-system/main`
Story merge: `916302d`

## Problem statement

`CartHeader` retained NativeWind layout and an unlabelled touchable address
action in the public cart route.

## Confirmed facts

- The header title is rendered through the existing `ScreenHeader`.
- The address action invokes the caller's `onAddressButtonPress` callback.

## Assumptions

The existing two-column header and address-pill appearance can use owned layout,
typography, and theme contracts without changing the callback contract.

## Root cause analysis

The cart header had not yet moved from NativeWind to the owned design-system
boundary.

## Affected modules

- `components/cart/CartHeader.tsx`
- `components/cart/__tests__/CartHeader.test.tsx`

## Solution strategy

Use owned `Box` and `Text` primitives with a native labelled `Pressable`, and
keep the existing `ScreenHeader` title and callback.

## Side effects

The address control now has a stable accessibility role and label. No cart
state, route, API, or native-module behavior changed.

## Verification steps

See the paired verification report.
