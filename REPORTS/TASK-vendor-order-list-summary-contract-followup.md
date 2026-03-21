# Task: Vendor Order List Summary Contract Follow-up

## Summary
- symptom: vendor `/orders` kept throwing `Order list schema validation failed`
- root cause: backend order index still selected `shipping_information`, which is a detail-only field
- vendor order list schema is intentionally summary-only and strict, so the extra field caused validation to fail before render

## Fix
- removed `shipping_information` from `OrderController::DEFAULT_SELECT_ORDER_COLUMNS`
- file:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderController.php`

## Why This Was Correct
- order list surfaces should remain summary-shaped
- `shipping_information` belongs on order detail, not order index
- this keeps the earlier list/detail separation rule intact instead of weakening vendor validation

## Verification
- `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
  - `1 passed (11 assertions)`
- `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStatusHistoryTest.php`
  - `2 passed (5 assertions)`
- vendor `bunx tsc --noEmit` passed

## Rule Reinforced
- if a list schema is strict, fix backend list selection first before loosening the client contract
- list endpoints should not leak detail-only fields just because the model has them
