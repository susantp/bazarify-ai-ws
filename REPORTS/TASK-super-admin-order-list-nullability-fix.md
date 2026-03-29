# Task: Super Admin Order List Nullability Fix

## Summary
- symptom: `/orders` still failed for `super-admin` even after the earlier summary-contract cleanup
- vendor-scoped rows parsed, but super-admin rows did not
- the live super-admin payload included `visible_item_quantity: null`, which the vendor list schema did not allow

## Findings
- authenticated super-admin order index response returned summary rows like:
  - `visible_items_count: 0`
  - `visible_item_quantity: null`
- this is valid for the current backend payload shape because super-admin does not need a store-scoped visible-item quantity
- the strict vendor list schema had drifted toward a vendor-only assumption:
  - `visible_item_quantity` was optional but not nullable

## Fix
- made list-only count fields nullable where the payload can legitimately emit `null`
- made list-buyer `name` and `email` nullable as defensive transport alignment
- file:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/schemas/orderSchema.ts`

## Verification
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`

## Rule Reinforced
- actor-dependent summary fields should be modeled at the transport boundary for the union of real actor payloads, not only the first actor path that was tested
