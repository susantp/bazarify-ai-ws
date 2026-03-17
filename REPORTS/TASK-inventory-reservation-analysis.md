# Inventory Reservation Analysis

## Current State
- inventory data exists primarily at variant level in backend product management:
  - `Variant::COL_STOCK`
  - `Variant::COL_AVAILABLE`
- vendor product authoring collects and persists stock/available values
- cart/order flows do not currently treat stock as a canonical runtime authority

## Confirmed Gaps
- cart add/increment/decrement paths validate quantity shape, but do not enforce inventory availability
- order creation writes order items but does not reserve or deduct stock
- fulfillment and cancel flows update order-item quantities only; they do not reconcile inventory back to variants
- there is no reservation ledger, hold expiry, or reserved-quantity snapshot
- no systemic oversell protection exists yet

## Operational Consequence
- today, `stock` is mainly descriptive/admin data
- it is not yet a reliable source of truth for sellable quantity during checkout and post-order processing

## Recommended Model
- canonical stock remains on variant
- add reservation lifecycle:
  - reserve on order placement
  - consume reservation on fulfillment
  - release reservation on cancellation/refund paths
- all vendor/customer-facing availability decisions should derive from:
  - on-hand stock
  - active reserved quantity
  - resulting available-to-sell quantity

## State Machine Direction
- inventory and fulfillment should be modeled as explicit state machines, not as scattered boolean/quantity heuristics
- the relevant design lesson from Jake Bennett's Laracon US 2023 `State Machines` talk is:
  - define the state chart first
  - make transitions explicit
  - let current state determine which transitions are legal
  - fail invalid transitions explicitly instead of allowing silent fallthrough
- for Bazarify, that means the reservation lifecycle should not be inferred indirectly from mixed conditions like:
  - `qty_shipped > 0`
  - `qty_canceled > 0`
  - `reserved > 0`
  across unrelated services
- instead, the next implementation should have explicit stateful domains for reservation and item fulfillment

## Proposed States

### Reservation
- `pending`
- `reserved`
- `partially_consumed`
- `consumed`
- `partially_released`
- `released`
- later, if needed:
  - `expired`

### Item Fulfillment
- `unfulfilled`
- `partially_shipped`
- `shipped`
- `partially_canceled`
- `canceled`
- later, if needed:
  - `partially_refunded`
  - `refunded`

## Proposed Transition Events
- `reserve`
- `consume`
- `release`
- `ship_remaining`
- `cancel_remaining`
- later:
  - `refund`
  - `expire`

## Why This Matters Here
- Bazarify already has enough quantity fields to create implicit state accidentally
- if reservation is implemented without a state machine, the logic will spread across:
  - cart validation
  - order creation
  - item fulfillment
  - cancellation/refund
- that would make oversell prevention and reconciliation hard to reason about
- with explicit states and transitions, the inventory lifecycle stays testable and coherent

## Why This Model Fits Bazarify
- variants already hold the practical stock dimension
- order items are now store-scoped, so reconciliation can happen safely per authorized item
- reservation first prevents oversell without forcing immediate irreversible deduction on draft/pending operational states

## Current Code Anchors
- backend stock fields:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/VariantData.php`
- vendor product stock authoring:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- cart/order flows with no inventory enforcement yet:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/*.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
- item fulfillment path that will need reconciliation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/ItemFulfillmentUpdater.php`

## Conclusion
- inventory should not be implemented as a quick “decrement stock somewhere” patch
- the right next implementation is a reservation-first lifecycle with explicit reconciliation through order item actions
- and that lifecycle should be shaped as an explicit state machine from the start

## Source Notes
- user-provided video:
  - [Jake Bennett "State Machines" - Laracon US 2023 Nashville](https://www.youtube.com/watch?v=1A1xFtlDyzU)
- supporting material used to extend this analysis because direct transcript fetch was limited in this environment:
  - [Laracon DB entry](https://laracondb.org/events/laracon-us-2023)
  - [Speaker Deck entry](https://speakerdeck.com/jacobbennett/state-machines-in-laravel)
  - [Laracon US 2023 notes gist](https://gist.github.com/markjaquith/dcb0c32cf670ae22d1c96a608bff1672)
