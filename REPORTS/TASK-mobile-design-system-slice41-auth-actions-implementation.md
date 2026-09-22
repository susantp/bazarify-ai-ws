# Mobile design-system Slice 41 — Auth action components

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice41-auth-actions`
Feature commit: `b903cbf`
Story branch: `mobile-design-system/main`
Story merge: `22eb0d7`

## Problem statement

`SocialLoginButton` and `LoginFormHelperText` remained NativeWind-backed shared
auth components used by login and registration flows.

## Confirmed facts

- Provider labels and icons come from the existing `providerMap` contract.
- The helper owns remember-me state and navigates to the existing password-reset
  route.
- Both components were used by live auth screens.

## Assumptions

The migration is behavior-preserving when layout values are represented by
owned theme tokens and native styles.

## Root cause analysis

The auth action components predated the owned design-system boundary and still
encoded spacing, borders, colors, and typography in NativeWind classes.

## Affected modules

- `components/account/SocialLoginButton.tsx`
- `components/account/LoginFormHelperText.tsx`
- `components/account/__tests__/auth-actions.test.tsx`

## Solution strategy

Replace NativeWind wrappers with owned `Box`, `Text`, and `Icon` contracts,
native `Pressable` action boundaries, and theme colors while retaining the
provider data map, checkbox state, and router destination.

## Side effects

The action boundaries now expose stable accessibility roles and labels. No API,
navigation destination, native module, or form validation contract changed.

## Verification steps

See the paired verification report.
