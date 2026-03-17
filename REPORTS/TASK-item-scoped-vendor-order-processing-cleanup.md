# Item-Scoped Vendor Order Processing Cleanup

## Outcome
- vendor processing now has a real authority unit: the store-owned order item
- order status projection now follows item fulfillment changes instead of requiring direct vendor whole-order mutation
- the first vendor item-action surface is available without introducing a second parallel order-processing model

## Deferred
- richer fulfillment workflow:
  - tracking data
  - partial quantity shipment input
  - per-item status/history surface
  - store-scoped refund workflow
