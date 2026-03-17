# Inventory Reservation Roadmap

## Chunk 1
- canonical stock model
- decide exact variant fields and derived availability semantics
- define the reservation source of truth:
  - reservation table or reservation snapshot model
- define the reservation and fulfillment state charts before implementation

## Chunk 2
- checkout reservation
- reserve inventory atomically during order creation
- reject oversell at reservation time
- implement reservation transitions through a single state-machine boundary

## Chunk 3
- aggregate availability reads
- expose available-to-sell quantity consistently to cart/product surfaces

## Chunk 4
- fulfillment reconciliation
- when vendor ships remaining quantity, consume reserved quantity
- when vendor cancels remaining quantity, release reserved quantity
- project aggregate inventory/fulfillment state from explicit transitions rather than ad hoc conditionals

## Chunk 5
- exception paths
- refund/cancel-after-shipment rules
- admin/manual adjustment path
- reservation expiry policy if needed

## Recommended First Implementation Shape
- keep stock authority on variants
- introduce a dedicated reservation persistence layer instead of overloading `stock`
- let order creation create reservations transactionally
- let item fulfillment mutate reservation state and derive aggregate order status from item state plus reservation reconciliation
- keep transition logic behind explicit domain methods or state objects so invalid moves are rejected centrally

## Notes
- do not build inventory logic around product-level stock if the sellable unit is variant
- do not let cart-side optimistic quantity become authority
- do not deduct permanent stock directly at order placement if the business flow still needs cancel/release semantics
