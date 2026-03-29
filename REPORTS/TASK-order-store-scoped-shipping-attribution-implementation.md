# Task: Order Store-Scoped Shipping Attribution

## Implementation
- order items now persist `row_shipping` as part of the canonical backend order model
- live order creation now snapshots cart-line shipping onto order items
- cart aggregate math now includes row-level shipping in `shipping_total` and `grand_total`
- backend store-scoped order projections now include vendor-attributable `shipping_total`
- vendor order detail now renders backend-projected store-scoped shipping instead of hiding it behind platform-only totals

## Why This Was Needed
- vendor shipping could not be projected correctly while order items did not persist shipping separately
- row totals alone were insufficient for a clean vendor breakdown because shipping was embedded but not attributable

## Result
- vendor detail totals now have attributable:
  - `sub_total`
  - `discount_total`
  - `tax_total`
  - `shipping_total`
  - `grand_total`
- platform payment fee remains separate and platform-level
