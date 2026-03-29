# Task: Order Store-Scoped Monetary Projection Alignment

## Implementation
- backend order index now projects `visible_grand_total` for vendor actors
- backend order show now projects `store_scoped_totals` for vendor actors with:
  - `sub_total`
  - `discount_total`
  - `tax_total`
  - `grand_total`
- vendor list now shows `Your Total` from backend-projected `visible_grand_total` instead of platform `grand_total`
- vendor order detail now renders backend-projected `store_scoped_totals` instead of recomputing totals from row fields in the UI

## Intentional Current Boundary
- shipping and payment fee remain platform-level in vendor surfaces
- item-level shipping is not currently persisted on order items, so vendor-scoped shipping is not projected in this slice
- vendor-visible totals are now limited to values that can be derived canonically from persisted order-item monetary fields

## Corrected Drift
- vendor UI no longer owns the subtotal/discount/tax/grand-total reconstruction logic
- backend is now the authority for vendor store-scoped money semantics on order list/detail
