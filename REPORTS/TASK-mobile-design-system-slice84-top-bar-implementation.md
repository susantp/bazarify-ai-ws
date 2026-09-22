# Mobile design-system Slice 84 — TopBar implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice84-top-bar`
Feature commit: `24cad2c`
Story branch: `mobile-design-system/main`
Story merge: `eefd208`

## Problem statement

`TopBar` still depended on NativeWind `className`, `clsx`, and direct
`TouchableOpacity` controls. Its callers also encoded bar spacing in utility
classes, which prevented the shared design-system boundary from owning the
layout contract.

## Confirmed facts

- Search routing is owned by `SearchLauncher` and remains unchanged.
- Cart routing is `router.push("/cart")`, and the cart count comes from
  `cartAtom`.
- Vendor/home bars use `px-2 py-5`; the product bar uses `gap-3 bg-primary p-4`.
- Existing TopBar tests cover search rendering, search navigation, and cart
  navigation.

## Assumptions

Replacing utility classes with typed native styles and replacing
`TouchableOpacity` with accessible `Pressable` preserves the existing geometry
and interaction behavior while making the component reusable on native and
React Native Web.

## Root cause analysis

The shared bar predated the owned design-system primitives and exposed styling
through an untyped className string, so each caller supplied its own utility
classes and the action controls lacked explicit accessible labels.

## Affected modules

- `components/home/TopBar.tsx`
- `components/home/__tests__/TopBarIcons.test.tsx`
- `components/__tests__/UnitTest/Header-test.tsx`
- `app/products/[uuid].tsx`
- `app/vendor/[vendorUuid]/categories.tsx`
- `app/vendor/[vendorUuid]/products.tsx`
- `app/vendor/[vendorUuid]/index.tsx`
- `app/(public)/(tabs)/index.tsx`

## Solution strategy

Use `Box` for the themed bar layout, typed `StyleProp<ViewStyle>` for the
product-specific spacing override, native `Pressable` controls with labels for
favorites/cart, and a shared theme-aware badge style. Remove the five caller
className usages while keeping the old spacing values.

## Side effects

No route, search behavior, cart state, badge count, or product/vendor/home
content behavior changed. The repository-wide NativeWind file count decreases
from 34 to 29.

## Verification steps

See the paired verification report.
