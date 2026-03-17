# Inventory Reservation Fulfillment Reconciliation Plan

1. Wrap item fulfillment mutation in a database transaction.
2. Reconcile active reservations linked to the order item:
   - `ship_remaining` -> `consumed`
   - `cancel_remaining` -> `released`
3. Keep older non-reserved items tolerant by making missing reservations a no-op.
4. Extend fulfillment tests to assert reservation transition behavior.
5. Add a focused cancel-path test for release semantics.
