# Task Plan

## Title
Vendor store guard and variant SKU regression

## Planning Objective
Fix the `variants.*.sku` regression and enforce store availability as a global product-authoring prerequisite, including localhost development and superadmin sessions without a store.

## Planned Work

### 1. Globalize The Store Prerequisite
- Remove the current host-based bypass from the store guard.
- Treat store availability as a prerequisite for store-scoped product create/edit access regardless of host.
- Ensure localhost development follows the same rule as production hosts.
- Preserve return intent into the store-required flow.

### 2. Restore Deterministic Variant SKU Derivation
- Add explicit variant-SKU derivation back into the vendor product payload path.
- The derivation should be deterministic and stable across create/update.
- The derivation should use the product SKU plus variant identity in a format that remains `alpha_dash` compatible for backend validation.

### 3. Keep Backend Contract Consistent
- Reconcile backend request validation and operation behavior with the restored derivation rule.
- Avoid leaving request validation stricter than the actual intended contract.
- Prefer preserving backend uniqueness checks while making the happy path deterministic.

### 4. Verification
- Static:
  - vendor `bunx tsc --noEmit`
  - targeted vendor lint on touched product-management files
- Backend:
  - run targeted FrankenPHP tests for product create/update SKU behavior
- Runtime:
  - verify create and update submissions no longer fail on `variants.*.sku`
  - confirm no-store redirect behavior on localhost and any authenticated host path used for product authoring
  - confirm superadmin without store is blocked from product authoring until store setup is complete

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts` if clarification is needed
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Operations/Retail/RetailVariantOps.php`

## Side Effects To Watch
- Existing update flows must not regenerate a different SKU for unchanged existing variants.
- New variant SKU generation must stay deterministic and validation-compatible.
- The global store prerequisite must not block unrelated non-product admin capabilities.
