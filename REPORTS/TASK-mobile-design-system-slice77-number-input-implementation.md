# Mobile design-system Slice 77 — Number input

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice77-number-input`
Feature commit: `8c9434b`
Story branch: `mobile-design-system/main`
Story merge: `e430ad3`

## Problem statement

`NumberInput` still depended on NativeWind, direct native text input/view
styling, and a legacy inline error surface.

## Confirmed facts

- The input is reused by password reset verification and phone forms.
- Callers rely on number-pad keyboard behavior, change/blur callbacks, icon
  placement, and field-level validation feedback.

## Assumptions

The owned Input and Box contracts preserve the numeric field behavior and icon
boundary without changing form ownership.

## Root cause analysis

The numeric field predated the design-system boundary and encoded spacing,
colors, and error text in utility classes and direct primitives.

## Affected modules

- `components/account/NumberInput.tsx`
- `components/account/__tests__/NumberInput.test.tsx`
- `modules/auth/screens/RequestPasswordResetScreen.tsx`

## Solution strategy

Move the field and validation message to the owned Input contract, keep the
optional icon in a typed Box boundary, and remove the remaining caller-side
number-input class string.

## Side effects

No keyboard type, field callbacks, validation rules, or route behavior changed.

## Verification steps

See the paired verification report.
