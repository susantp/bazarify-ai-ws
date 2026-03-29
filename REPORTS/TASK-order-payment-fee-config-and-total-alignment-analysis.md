# Task: Order Payment Fee Configuration And Total Alignment

## Confirmed Current State
- backend cart totals currently exclude `payment_fee`
- backend order creation hard-codes:
  - `payment_method = cod`
  - `payment_fee = PaymentMethod::COD->fee()`
- backend order creation currently persists `grand_total` directly from cart totals, so persisted order grand total does **not** include payment fee
- backend order-placement success payload returns `orderTotals`, but `OrderMetaData` omits `payment_fee`
- app payment flow still hard-codes `codPaymentFee = 10` and adds it client-side on top of cart grand total

## Confirmed Discrepancies
- fee authority drift:
  - backend owns persisted fee
  - app also owns a second hard-coded fee
- total semantics drift:
  - order factory computes grand total including payment fee
  - live order creation path persists grand total excluding payment fee
- response drift:
  - app/consumer order total schemas expect `payment_fee`
  - backend place-order `OrderMetaData` currently omits it

## Target Direction
- payment fee authority moves to backend DB-backed configuration
- current supported real payment method remains `cod`
- app stops hard-coding COD fee
- backend remains total authority:
  - cart/checkout-facing fee preview comes from backend payload
  - order persistence uses backend-configured fee

## Chosen Scope
- implement DB-backed payment-method fee config in backend
- expose fee to consumer/app totals path
- align order placement and app payment display
- backlog:
  - admin/vendor UI for editing payment-method config
  - real user-selected payment-method support beyond current COD-backed order creation
