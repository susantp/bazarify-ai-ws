# Verification

- Confirmed the vendor UI anchor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`
  - current surface exposes `Availability` as a raw switch without explanatory helper copy
- Confirmed the backend semantic anchor:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
  - `available` is actor-controlled
  - `available_to_sell` is backend-derived
- Confirmed the brain update stays aligned with existing invariants that keep inventory and sellability logic backend-owned.
