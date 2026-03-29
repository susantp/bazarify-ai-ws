# Task: Order Store-Scoped Monetary Projection Alignment

## Current Finding
- vendor order authorization is store-scoped correctly
- vendor monetary presentation is not yet backend-canonical
- current vendor detail surface recomputes scoped totals in UI from visible items

## Confirmed Problem
- vendor detail in `Show.tsx` currently computes:
  - `scopedSubtotal = sum(item.row_total)`
  - `scopedDiscount = sum(item.row_discount)`
  - `scopedTax = sum(item.row_tax)`
- this is mathematically misleading because `row_total` already includes discount, tax, and item-level shipping

## Consequences
- `Sub Total` label is not truly subtotal for vendors
- vendor-visible totals do not have explicit backend-defined semantics
- shipping and payment fee are hidden, which may be correct, but the remaining vendor totals still need coherent attribution

## Target Direction
- backend should project canonical store-scoped monetary totals on order show/index
- vendor UI should render backend-projected scoped values instead of recomputing them from rows
- platform-level values remain visible only to actors who can manage the whole order

## Open Semantic Decisions For The Slice
- vendor-attributable subtotal
- vendor-attributable discount
- vendor-attributable tax
- vendor-attributable shipping, if any
- whether payment fee remains platform-only in all current vendor surfaces
