# Sellable Category Authoring Contract Fix

## Summary
- Fixed the product-authoring category tree drift so backend category tree payloads now carry the data needed to compute `is_sellable` consistently for root, child, and grandchild nodes.
- Kept the existing product policy unchanged: broader non-leaf categories remain valid for product creation when they are sellable.
- Kept edit-mode category immutable in vendor UI while making the update-side naming and validation messaging explicitly refer to the committed category rather than implying editable category state.

## Touched Files
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - Included `attributes` in index/assigned/show tree projections so the `Category::isSellable()` accessor can resolve correctly at every level consumed by vendor product authoring.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductAuthoringBootstrapTest.php`
  - Added a regression covering the assigned category tree so a broader authoring-ready node now asserts `is_sellable: true` in the payload.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/CategoryDropdown.tsx`
  - Reworded the non-sellable guidance away from leaf-only language toward authoring-ready/product-fields language.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
  - Matched the create-flow toast copy to the same rule and renamed the submission prop passed into the serializer from selected category to committed category.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
  - Renamed the submission helper input to `committedCategoryUuid` so update-mode submission reflects the current immutable-category contract.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`
  - Clarified the update-schema category validation message to refer to the committed category.

## Verification
- Backend formatting:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp vendor/bin/pint Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductAuthoringBootstrapTest.php`
  - Result: passed.
- Backend regression tests:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test --filter="ProductAuthoringBootstrapTest|ProductStoreOwnershipEnforcementTest" -vvv`
  - Result: passed, 13 tests / 45 assertions.
- Backend runtime parity:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan octane:reload`
  - Result: workers reloaded.
- Vendor type-check:
  - `bunx tsc --noEmit`
  - Result: passed.

## Residue Audit
- No new `TODO` / `FIXME` markers or placeholder routes were introduced in the touched files.
- No extra helper/component/schema file was left orphaned by this slice.

## Residual Risk
- The regression is covered at the backend payload level and vendor type level, but I did not run a browser smoke on the create/edit UI against the known `babies-toys` case.
- The backend still requires `category` on update and re-authorizes it, while edit UI intentionally keeps category immutable. That contract is now named more clearly on the frontend, but full edit-mode category reassignment remains intentionally out of scope.
