# Mobile design-system Slice 57 — Card payment form

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice57-card-payment`
Feature commit: `6f7b49b`
Story branch: `mobile-design-system/main`
Story merge: `378bb58`

## Problem statement

The card-payment form used direct native text inputs with NativeWind classes,
duplicating border, spacing, and typography behavior outside the owned input
contract.

## Confirmed facts

- The form exposes card number, expiry, CVV, and name-on-card fields.
- Existing keyboard and text-content hints are part of the input behavior.
- The form is presentational and does not submit or validate payments itself.

## Assumptions

The existing owned `Input` contract can carry the current placeholders,
keyboard hints, and responsive widths without changing the payment flow.

## Root cause analysis

The form predated the design-system boundary and encoded all field styling in
NativeWind and direct native components.

## Affected modules

- `components/cart/payment/CardPaymentComponent.tsx`
- `components/cart/payment/__tests__/CardPaymentComponent.test.tsx`

## Solution strategy

Reuse `Input` for every field, `Box` for grouping, `Icon` for the card icon,
and theme border/primary tokens for the card-number shell. Keep the original
placeholders, content types, keyboard types, and field order.

## Side effects

No payment submission, validation, API, navigation, or input semantics changed.

## Verification steps

See the paired verification report.
