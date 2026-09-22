# Mobile design-system Slice 79 — Name input

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice79-name-input`
Feature commit: `b547623`
Story branch: `mobile-design-system/main`
Story merge: `7fc2e74`

## Problem statement

`NameInput` still depended on NativeWind, direct native text input/view styling,
and a hardcoded icon color in the registration form.

## Confirmed facts

- The component owns the registration name field and validation feedback.
- Callers rely on its default value, placeholder, change/blur callbacks, and
  field-level error behavior.

## Assumptions

The owned Input, Box, Icon, and theme contracts preserve the name field behavior
without changing form ownership.

## Root cause analysis

The name field predated the design-system boundary and encoded its input, icon
surface, spacing, and error text in utility classes and direct primitives.

## Affected modules

- `components/account/NameInput.tsx`
- `components/account/__tests__/NameInput.test.tsx`

## Solution strategy

Move the field and validation message to the owned Input contract and render the
user icon surface through Box/Icon/theme.

## Side effects

No registration field name, validation rule, or submit behavior changed.

## Verification steps

See the paired verification report.
