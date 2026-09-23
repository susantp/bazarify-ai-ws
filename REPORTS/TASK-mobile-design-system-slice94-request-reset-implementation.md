# Mobile design-system Slice 94 — request reset implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice94-request-reset`
Feature commit: `ff83d87`
Story branch: `mobile-design-system/main`
Story merge: `8d9e14d`

## Problem statement

`RequestPasswordResetScreen` still used a NativeWind full-screen form wrapper
and passed a legacy ignored `className` prop into `NumberInput`.

## Confirmed facts

- Email and phone fields remain controlled by the existing form and validation
  rules.
- Submission posts to the existing password-reset request endpoint and routes
  to verification with the submitted values.
- NumberInput already owns its styling and ignores the old className prop.

## Assumptions

Replacing the wrapper with `Box` and removing the ignored prop preserves the
  request flow and input behavior.

## Root cause analysis

The screen's layout and caller still carried a pre-design-system class contract
after the NumberInput component had already moved to owned styling.

## Affected modules

- `modules/auth/screens/RequestPasswordResetScreen.tsx`
- `modules/auth/screens/__tests__/RequestPasswordResetScreen.test.tsx`

## Solution strategy

Use `Box` for the flex-centered form surface, remove the dead NumberInput
className prop, and cover the reset title/form surface with a focused test.

## Side effects

No validation rule, API payload, feedback handling, toast/Sentry behavior, or
route changed. The audited NativeWind file count drops from 20 to 19.

## Verification steps

See the paired verification report.
