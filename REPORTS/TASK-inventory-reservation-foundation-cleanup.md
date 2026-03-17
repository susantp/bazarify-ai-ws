# Inventory Reservation Foundation Cleanup

## Outcome
- Bazarify now has a canonical reservation persistence layer instead of only descriptive stock fields
- variant inventory semantics are explicit enough for later reservation enforcement work
- the next chunk can wire checkout/order creation into this foundation without inventing a second inventory model

## Next Chunk
- reserve inventory atomically during order creation
- reject oversell using the new variant reservation semantics
- keep transition logic behind the reservation state machine boundary
