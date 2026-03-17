# Item-Scoped Vendor Order Processing Analysis

## Current State
- vendor whole-order status mutation has already been blocked
- vendor order visibility is now store-scoped
- order items already contain the fields needed for a first fulfillment workflow:
  - `qty_ordered`
  - `qty_shipped`
  - `qty_canceled`
  - `store_uuid`

## Gap
- vendors still had no real item-scoped action path
- the backend had no mutation endpoint that treated the order item as the vendor authority unit
- vendor order detail was read-only with respect to store-owned item processing

## Target
- vendor acts on their own `order_items`
- aggregate order status is derived from item fulfillment state
- platform-level whole-order mutation remains separate from vendor fulfillment actions
