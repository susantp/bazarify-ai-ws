# Product/SKU Refactor Apply

## What Changed
- Backend product authoring now accepts optionless products by persisting exactly one concrete internal SKU with no customer-selectable attributes.
- Backend cart normalization now auto-resolves the internal variant when a product has exactly one SKU and the client omits `variant_uuid`.
- Backend activation/status updates now block products that have zero concrete SKUs.
- Backend product detail responses now expose additive `selection` metadata for single-SKU auto-resolution.
- Backend bulk import now accepts optionless products without inventing fake attributes, while keeping the import contract concrete-SKU-first.
- Backend bulk-import template/catalog exports now show a real optionless sample row and readable specification metadata for vendors.
- Vendor authoring now offers an explicit "Does this product have customer-selectable options?" choice and a dedicated internal-SKU editor for no-options products.
- Mobile detail/cart/order UI now auto-binds single-SKU products, hides the selector when selection is not required, and suppresses mirrored internal SKU labels.
- Consumer/proxy schemas now tolerate the additive `selection` metadata.

## Files Changed By Repo
### Backend
- `Modules/ProductManagement/app/Console/Commands/EnsureInternalSkus.php`
- `Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- `Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
- `Modules/ProductManagement/app/Providers/ProductManagementServiceProvider.php`
- `Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php`
- `Modules/ProductManagement/app/Services/Import/ProductImportProcessor.php`
- `Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php`
- `Modules/ProductManagement/app/Services/ProductSkuInvariantService.php`
- `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductOptionlessSkuTest.php`
- `Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`
- `Modules/Consumer/app/Http/Controllers/Cart/AddLineItemController.php`
- `Modules/Consumer/app/Http/Controllers/Cart/IncrementLineItemController.php`
- `Modules/Consumer/app/Http/Controllers/ProductShowController.php`
- `Modules/Consumer/tests/Feature/Http/Controllers/Cart/CartInventoryAvailabilityTest.php`
- `Modules/OrderManagement/app/Services/InventoryAvailabilityGuard.php`
- `Modules/OrderManagement/app/Services/Order/Creator.php`
- `Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php`

### Vendor
- `src/modules/product.management/components/client/product/Create.tsx`
- `src/modules/product.management/components/client/product/Edit.tsx`
- `src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx`
- `src/modules/product.management/config/schemas/product.ts`
- `src/modules/product.management/hooks/useProductAuthoring.ts`
- `src/modules/product.management/index.d.ts`
- `src/modules/product.management/ui/OptionlessSkuEditor.tsx`
- `src/modules/product.management/utils/productAuthoring.ts`
- `src/modules/product.management/utils/productForm.ts`
- `tests/productOptionlessSku.test.ts`

### Consumer/Proxy
- `src/modules/product/schemas/ProductSchema.ts`

### Mobile
- `app/products/[uuid].tsx`
- `components/cart/CartItem.tsx`
- `components/cart/checkout/OrderDetailsComponent.tsx`
- `modules/product/__tests__/selection.test.ts`
- `modules/product/components/ProductPriceComponent.tsx`
- `modules/product/hooks/useProductScreen.tsx`
- `modules/product/schemas/ProductSchema.ts`
- `modules/product/utils/getProductInventorySummary.ts`
- `modules/product/utils/selection.ts`

### Workspace Docs
- `REPORTS/TASK-product-sku-architecture-refactor-analysis.md`
- `INDEX.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-current.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-refactor-apply.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-refactor-tests.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-refactor-migration.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-evolution-log.md`

## Backend Behavior After Implementation
- `variants[]` remains the persistence contract.
- Optionless authoring is represented by one variant row with empty attributes.
- Product base price is synchronized to the single optionless variant price after persistence.
- Bulk import remains Variant/SKU-first and now accepts optionless rows with empty `variant_attributes_json`.
- Optionless bulk imports still require `variant_sku`, `variant_price`, `variant_stock`, `variant_available`, and current image-policy filenames; no product-level stock fields were added.
- The real downloadable template path (`product-imports/template`) now includes at least one live optionless sample row with `variant_attributes_json = {}`.
- The import catalog ZIP now exports `specifications.csv` with `specification_key`, `specification_label`, and `specification_type`.
- `specifications_json` remains keyed by canonical `specification_key`; human-readable labels are reference-only in the catalog. UUID aliases are still accepted during preflight and normalized back to canonical keys.
- Cart add/increment now normalizes missing variant selection into the only concrete SKU when exactly one exists.
- Checkout and reservations remain variant-native and still require a resolved concrete variant internally.
- Status activation now rejects zero-SKU products.
- `products:ensure-internal-skus` provides dry-run and safe apply backfill behavior.

## Vendor Behavior After Implementation
- Vendors explicitly choose whether the product has customer-selectable options.
- No-options mode hides the variant matrix and exposes one internal SKU editor with SKU, stock, price, availability, and optional SKU images.
- The submitted payload still serializes `variants[0]`; no fake default attributes are sent.
- Edit mode auto-detects single-variant zero-attribute products and opens them in no-options mode.
- Destructive conversion between optionless and multi-option edit modes is intentionally blocked for now.
- Bulk-import guidance now explicitly tells vendors to use `{}` for optionless `variant_attributes_json`, keep stock on `variant_stock`, and use `specifications.csv` to map `specification_key` to readable labels/types.

## Consumer/Proxy Behavior After Implementation
- `product.variants[]` is still passed through unchanged.
- Product schemas now accept additive `selection` metadata.
- Cart and order contracts remain variant-backed; no product-only cart conversion was introduced.
- Product detail remains the source of truth for SKU selection; summary/list payloads remain intentionally lighter where selection is not needed.

## Mobile Behavior After Implementation
- Single-SKU products auto-bind the concrete internal variant.
- The variant selector is hidden unless customer selection is actually required.
- Add-to-cart continues sending `variant_attrs.uuid` once the internal SKU is resolved.
- Zero-variant products render as unavailable instead of crashing.
- Cart and checkout displays suppress internal SKU labels when they only duplicate the product name.

## API Compatibility Notes
- Existing `variants[]` response shape remains intact.
- New `selection` metadata is additive and optional.
- No product-level stock fields were added.
- No order, reservation, or cart identity fields were removed or renamed.

## Migration/Backfill Command Behavior
- Dry run: `php artisan products:ensure-internal-skus --dry-run`
- Apply: `php artisan products:ensure-internal-skus --apply`
- The command only targets products with zero variants.
- Apply mode creates one unavailable internal SKU with:
  - `name` from product name
  - `sku` from product SKU when safe, otherwise a generated unique fallback
  - `price` from product base price
  - `stock = 0`
  - `available = false`
  - no attributes
- Records without a usable product base price are reported and skipped.

## Tests Run
- Backend:
  - `php artisan test Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductOptionlessSkuTest.php Modules/Consumer/tests/Feature/Http/Controllers/Cart/CartInventoryAvailabilityTest.php Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php`
  - Result: `10 passed`
  - `php artisan test Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`
  - Result: template, catalog, optionless import, multi-SKU import, and specification guidance coverage passing in the follow-up slice
- Vendor:
  - `bun /Users/apache/techbizz/bazzarify-vendor/tests/productOptionlessSku.test.ts`
  - Result: assertions passed
- Mobile:
  - `bun /Users/apache/techbizz/bazzarify-app/modules/product/__tests__/selection.test.ts`
  - Result: assertions passed
- Consumer/proxy:
  - local eslint on `src/modules/product/schemas/ProductSchema.ts`
  - Result: passed

## Tests Not Run And Why
- Full vendor and mobile suites were not run because the task only changed targeted Product/SKU surfaces.
- App-local eslint on the mobile repo crashes inside the existing `react/display-name` rule/plugin stack before file analysis begins; that is a repo tooling issue, not a task-specific code error.
- Browser/manual flow verification was not run in this pass.

## Remaining Risks
- Vendor edit-mode conversion between optionless and multi-option products is intentionally deferred to avoid unsafe SKU migration while active carts/orders may exist.
- Mobile relies on additive `selection` metadata for the cleanest single-SKU UX; any stale proxy layer that strips unknown fields would fall back to count-based behavior.
- The backfill command skips zero-variant products that lack a safe base price and still requires operator review for those records.
- Bulk import still treats SKU images as required by the current import image policy even for optionless rows; that is a documented import-policy limitation, not a product-variant architecture requirement.
- `specification_label` is derived for vendor readability and does not become a new canonical import key; import payloads should still be authored against `specification_key`.
