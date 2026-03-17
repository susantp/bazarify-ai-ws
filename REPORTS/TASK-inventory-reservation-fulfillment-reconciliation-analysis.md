# Inventory Reservation Fulfillment Reconciliation Analysis

## Goal
- reconcile reserved inventory when vendors ship or cancel the remaining quantity on an order item

## Current Behavior
- item fulfillment mutates order-item quantities and aggregate order status
- inventory reservations are created at order placement but are not yet transitioned afterward

## Current Action Shape
- current vendor actions are `ship_remaining` and `cancel_remaining`
- these actions always consume or release the whole remaining quantity for the item
- that means this slice can reconcile the linked reservation fully without introducing partial-quantity logic yet

## Decision
- keep reconciliation in `ItemFulfillmentUpdater`
- execute item quantity changes, reservation transition, and order status projection inside one transaction
- if an older order item has no linked reservation, treat reconciliation as a no-op instead of breaking legacy reads
