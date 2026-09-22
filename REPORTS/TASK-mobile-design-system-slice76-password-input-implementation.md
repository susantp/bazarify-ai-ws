# Mobile design-system Slice 76 — Password input

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice76-password-input`
Feature commit: `6371408`
Story branch: `mobile-design-system/main`
Story merge: `46c10ab`

## Problem statement

`UserPasswordInput` still depended on NativeWind, direct native text input and
touchable primitives, and hardcoded icon colors across authentication forms.

## Confirmed facts

- The component is reused by login, registration, and password-reset forms.
- Callers rely on password visibility toggling, `InputProps` callbacks, and
  field-level validation feedback.

## Assumptions

The owned `Input`, `Box`, `Icon`, theme, and native `Pressable` contracts can
preserve the component’s field and visibility behavior without changing form
ownership.

## Root cause analysis

The password field predated the design-system boundary and encoded its input,
icon surfaces, spacing, and colors in utility classes and direct primitives.

## Affected modules

- `components/account/UserPasswordInput.tsx`
- `components/account/__tests__/UserPasswordInput.test.tsx`
- `modules/auth/screens/LoginScreen.tsx`
- `modules/auth/screens/RegisterScreen.tsx`
- `modules/auth/screens/VerifyPasswordResetScreen.tsx`

## Solution strategy

Move the field and feedback to the owned Input contract, render icon surfaces
through Box/Icon/theme, expose an accessible visibility action, and remove
caller-side password class strings.

## Side effects

No auth field names, validation rules, visibility state, or submit behavior
changed.

## Verification steps

See the paired verification report.
