# Mobile design-system Slice 78 — Username input

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice78-username-input`
Feature commit: `fc6c941`
Story branch: `mobile-design-system/main`
Story merge: `dd28a5d`

## Problem statement

`UsernameInput` still depended on NativeWind, direct native text input/view
styling, and hardcoded icon colors across authentication forms.

## Confirmed facts

- The component is reused by login, registration, and password-reset forms.
- Callers rely on placeholder/default value handling, change/blur callbacks, and
  field-level validation feedback.

## Assumptions

The owned Input, Box, Icon, and theme contracts preserve the username field
behavior without changing form ownership.

## Root cause analysis

The username field predated the design-system boundary and encoded its input,
icon surface, spacing, and error text in utility classes and direct
primitives.

## Affected modules

- `components/account/UsernameInput.tsx`
- `components/account/__tests__/UsernameInput.test.tsx`
- `modules/auth/screens/LoginScreen.tsx`

## Solution strategy

Move the field and validation message to the owned Input contract, render the
mail icon surface through Box/Icon/theme, and remove the Login caller-side
class string.

## Side effects

No auth field names, validation rules, or submit behavior changed.

## Verification steps

See the paired verification report.
