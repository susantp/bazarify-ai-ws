# Vendor Product Flow Implementation

## Problem Statement
- Implement the planned improvements for the vendor product flow without replacing backend authority:
  - no-store vendors should be guided into store setup with preserved return intent
  - variant create/update hydration should stop depending on formatting tricks
  - backend variant update contract should reject weak or ambiguous payload states more clearly

## Confirmed Facts
- A dedicated authenticated prerequisite route now exists:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-required/page.tsx`
- Vendor store guard now redirects to a store-required flow with sanitized return intent:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/storeRequirementNavigation.ts`
- Product management entry routes now enforce the store prerequisite at route entry:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/create/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[slug]/edit/page.tsx`
- Store setup form behavior is now separated from guest-registration behavior:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/hooks/useStoreSetupForm.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/registration/SetBusinessAndEmailForm.tsx`
- Variant UI state now uses explicit draft-key helpers rather than title-cased or concatenated display strings:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/variantDraft.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/editProductUtils.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`
- Create/update product authoring now shares more explicit orchestration:
  - shared category-context loader
  - shared typed submission preparation
  - stricter variant schema in frontend validation
  - files:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- Backend update contract is tighter:
  - update requests now validate `variants.*.sku`
  - product update rejects variant UUIDs that do not belong to the target product
  - product controller now maps strategy-thrown validation failures to HTTP 422 instead of leaking them as HTTP 500
  - files:
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductUpdateVariantContractTest.php`

## Assumptions
- Product list access is part of product-management capability and should follow the same store prerequisite as create/edit.
- Existing backend category/store ownership authority is sufficient for this phase; the main needed backend change is better variant update contract clarity, not a redesign of persistence.

## Root Cause Analysis
- The vendor no-store flow previously failed because route entry had no durable product-shaped interruption target.
- Variant editing was fragile because UI state identity depended on ad hoc string formatting rather than stable draft identity.
- Backend update validation implied stricter new-variant SKU handling than it actually enforced.

## Affected Modules
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-required/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/registration/SetBusinessAndEmailForm.tsx`
- Backend:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`

## Solution Strategy
- Added a dedicated store-required interruption route instead of redirecting no-store vendors to `/`.
- Added return-path sanitization so successful store creation returns to intended product flow safely.
- Replaced formatting-dependent variant row identity with explicit draft-key helpers based on ordered option values.
- Extracted shared product authoring utilities so create/update no longer duplicate category-context loading and multipart submission preparation.
- Loaded category specifications during edit hydration so category-driven product state is more coherent on update.
- Tightened backend update contract so new variants on update must carry SKU at request-validation time and foreign variant UUIDs fail clearly.

## Side Effects
- Product-management routes now redirect no-store vendors before rendering list/create/edit UI.
- Existing dashboard store setup remains usable, but now shares a cleaner store-setup submission path.
- Variant row state may be recomputed differently for existing products, but the new behavior is more deterministic because it uses ordered attribute values first and only falls back to variant name parsing when necessary.

## Verification Steps
- Run vendor typecheck.
- Run vendor lint on touched files.
- Attempt backend feature tests for the updated variant contract.
- Re-read changed vendor/backend files for final consistency.
