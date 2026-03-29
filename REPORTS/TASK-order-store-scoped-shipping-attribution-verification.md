# Task: Order Store-Scoped Shipping Attribution

## Focused Verification
- backend:
  - `Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php`
    - `2 passed (12 assertions)`
  - `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
    - `1 passed (18 assertions)`
- vendor:
  - `bunx tsc --noEmit` passed
  - targeted ESLint on touched files only showed the existing `baseline-browser-mapping` warning

## Verified Outcomes
- order creation persists `row_shipping` on order items
- order aggregate math includes row-level shipping
- vendor order show receives backend-projected store-scoped `shipping_total`
- vendor detail now shows shipping as an attributed store total rather than omitting it while still showing a vendor grand total
