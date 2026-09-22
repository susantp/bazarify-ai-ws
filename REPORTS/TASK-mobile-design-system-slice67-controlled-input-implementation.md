# Mobile design-system Slice 67 — Controlled input wrapper

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice67-controlled-input`
Feature commit: `f802e1c`
Story branch: `mobile-design-system/main`
Story merge: `3bcd09d`

## Problem statement

The shared React Hook Form wrapper and its auth-form callers still used
NativeWind class strings for wrapper spacing.

## Confirmed facts

- `ControlledInput` owns only the layout wrapper; field rendering and form
  control remain supplied by callers.
- Auth forms use two spacing shapes: full-width with an 8-point gap, and the
  same shape with 24-point horizontal padding.

## Assumptions

An owned `Box` style boundary and typed native style props preserve form
control/render behavior and caller spacing.

## Root cause analysis

The wrapper predated the design-system boundary and passed utility classes
through a generic prop bag.

## Affected modules

- `components/common/ControlledInput.tsx`
- `components/common/__tests__/ControlledInput.test.tsx`
- `modules/auth/screens/LoginScreen.tsx`
- `modules/auth/screens/RegisterScreen.tsx`
- `modules/auth/screens/RequestPasswordResetScreen.tsx`
- `modules/auth/screens/VerifyPasswordResetScreen.tsx`

## Solution strategy

Render the wrapper with owned `Box`, expose native style data, and replace all
auth-form wrapper class strings with equivalent native spacing values.

## Side effects

No field names, validation rules, render callbacks, or React Hook Form state
behavior changed.

## Verification steps

See the paired verification report.
