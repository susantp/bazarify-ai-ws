# Inventory Cart And Checkout Availability Plan

1. Add a reusable inventory availability guard service around concrete variant available-to-sell checks.
2. Add a cart helper to compute current line quantity.
3. Use the guard in:
   - `AddLineItemController`
   - `IncrementLineItemController`
4. Normalize validation failures with the standard API envelope so the consumer app proxy can surface them cleanly.
5. Add focused feature tests for:
   - add rejection
   - increment rejection
   - checkout rejection envelope
