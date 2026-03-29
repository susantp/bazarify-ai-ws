# Task: Order Payment Fee Configuration And Total Alignment

## Implementation
- added DB-backed payment-method fee storage in backend via `payment_method_configs`
- added backend fee resolution service so runtime fee authority no longer lives in `PaymentMethod` enum code
- removed the enum-level hard-coded `fee()` behavior
- aligned live order creation to:
  - resolve COD fee from backend DB config
  - persist `payment_fee`
  - persist `grand_total` including that fee
- aligned order metadata responses so `payment_fee` is present in order totals
- aligned cart projection so cart totals include a backend-authoritative `payment_fee` preview
- aligned backend order factory with the same resolver so factory totals match live creator behavior
- aligned consumer proxy cart/order schemas to accept backend-projected `payment_fee`
- removed hard-coded COD fee from the Expo payment screen and switched it to backend-projected cart totals

## Important Semantics
- backend remains the authority for fee amount
- current real runtime payment path is still effectively COD-backed
- cart totals remain base totals plus separate `payment_fee`
- order persistence now stores `grand_total = cart grand total + payment fee`

## Scope Kept Out
- no admin/vendor UI for editing payment-method config in this slice
- no end-to-end real payment-method selection rollout beyond the current COD-backed order path
