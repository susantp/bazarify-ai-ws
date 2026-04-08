# Analysis

- Vendor product authoring exposes a raw `Availability` switch in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`.
- The surrounding surface in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/ProductVariant.tsx` did not explain what the switch controls.
- Backend remains the semantic authority for the related runtime field:
  - `available` is vendor-controlled intent
  - `available_to_sell` is backend-derived from availability, stock, and reservations
- The appropriate fix is UI helper copy only; no contract or backend change is needed.
