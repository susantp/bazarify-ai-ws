# Legacy Order Grand Total Remediation Analysis

## Problem
- runtime order creation now persists `grand_total` correctly with DB-backed `payment_fee`
- historical rows still existed where:
  - `payment_fee` was present
  - `grand_total` did not include it
- vendor/admin order detail surfaces were therefore faithfully rendering bad persisted totals

## Findings
- money storage is still in minor units on the `orders` table
- `payment_fee` is an especially awkward legacy column because it is stored as a string column, even though the app-level money cast treats it as money
- a safe remediation cannot rely on naive SQL arithmetic across mixed column types

## Safe Remediation Rule
- inspect persisted monetary components only:
  - `sub_total`
  - `discount_total`
  - `tax_total`
  - `shipping_total`
  - `payment_fee`
  - `grand_total`
- compute expected grand total in minor units as:
  - `sub_total - discount_total + tax_total + shipping_total + payment_fee`
- update only rows where persisted `grand_total` differs from that exact canonical formula

## Guardrails
- dry-run support is required
- malformed raw monetary values are skipped, not guessed
- negative computed totals are skipped, not forced
- remediation is status-agnostic because the issue is persisted total integrity, not workflow state
