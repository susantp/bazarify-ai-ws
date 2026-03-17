# Inventory Reservation During Order Creation Plan

1. Update `Creator` to resolve a concrete variant from the cart line and lock it during order creation.
2. Reject missing/invalid variant identity and oversell with `ValidationException`.
3. Create an `inventory_reservations` row for each order item with state `reserved`.
4. Update existing creator tests to use variant-backed cart items.
5. Add focused reservation tests for:
   - successful reservation creation
   - oversell rollback
