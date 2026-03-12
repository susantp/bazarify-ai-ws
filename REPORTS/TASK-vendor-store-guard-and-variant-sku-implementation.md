# Task Implementation

## Title
Vendor store guard and variant SKU regression

## Changes Applied
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`

## Implementation Notes
- Removed the host-based bypass from the store guard so store-scoped product authoring now requires a store regardless of host, including localhost development and superadmin sessions without a store.
- Restored deterministic variant SKU derivation in the vendor payload path.
- Variant SKU is now derived from:
  - product SKU
  - normalized variant name
- The serializer now appends the derived SKU into `variants[n][sku]` for create and update submissions.
- Backend code was left unchanged in this slice because the immediate regression was caused by vendor payload drift against existing backend validation.

## Expected Outcome
- No-store authenticated users should be redirected into the store-required flow before entering store-scoped product authoring.
- Product create/update submissions should no longer fail on missing `variants.*.sku` in the normal vendor authoring path.
