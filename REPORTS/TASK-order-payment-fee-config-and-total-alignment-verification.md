# Task: Order Payment Fee Configuration And Total Alignment

## Focused Verification
- backend:
  - `Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php`
    - `2 passed (11 assertions)`
  - `Modules/Consumer/tests/Feature/Http/Controllers/Order/PlaceControllerInventoryTest.php`
    - `2 passed (10 assertions)`
  - `Modules/Consumer/tests/Feature/Http/Controllers/Cart/CartInventoryAvailabilityTest.php`
    - `3 passed (11 assertions)`
- consumer proxy:
  - `bunx tsc --noEmit` passed
- Expo app:
  - targeted typecheck against touched payment/order/cart files produced no matches

## Verified Outcomes
- oversell checkout failures still surface through the normalized validation envelope
- successful order placement now returns `payment_fee` from backend authority
- persisted order `grand_total` now includes the configured payment fee
- cart responses expose a backend-fee preview so app no longer hard-codes COD fee

## Notes
- cart validation tests were updated to the current field-keyed validation envelope rather than the old string-only error shape
- the payment-fee resolver path required one constructor fix in `Creator` because the class previously used `readonly` semantics with lazy fallback assignment
