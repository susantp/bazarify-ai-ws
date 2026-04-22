# Product Admin Store Filter

## Summary
- Extended the product list filter system with an admin-only async store filter keyed to `filter[store_uuid]`.
- Kept vendor product listing authority-scoped; vendor requests ignore any supplied `filter[store_uuid]`.
- Reused the existing `/products` surface on admin host by allowing admins through the product guard instead of creating a parallel page.

## Backend Changes
- Added `ServerDataTableMeta::asyncSelect(...)` in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Support/ServerDataTableMeta.php`.
- Added `GET /product-management/products/store-options` in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`.
- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php` to:
  - expose admin-only async store filter metadata with source `product-store-options`
  - resolve the selected store option from the current URL filter so labels survive reload/navigation
  - support admin `filter[store_uuid]` filtering
  - no-op vendor `filter[store_uuid]` requests through an admin-gated callback filter
  - return store options labeled as `Vendor Name - Store Name` where owner data exists

## Vendor Changes
- Extended `ServerDataTableMeta` filter schema with `async-select` in `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/domain/schemas/ServerDataTableMeta.ts`.
- Added reusable async picker component `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/AsyncFilterSelect.tsx`.
- Wired the new filter type into `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/TableFilterToolbar.tsx`.
- Added product store-option action + payload schema in:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/schemas/ProductFilterSchema.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/index.d.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/product.ts`
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts` so admins can use the existing product pages without vendor store redirects.

## Verification
- Backend formatting:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp vendor/bin/pint Modules/Core/app/Support/ServerDataTableMeta.php Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php Modules/ProductManagement/routes/api.php Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php`
  - Result: passed.
- Backend tests:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test --filter="ProductStoreOwnershipEnforcementTest" -vvv`
  - Result: passed, 11 tests / 29 assertions.
- Backend runtime parity:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan octane:reload`
  - Result: completed.
- Vendor type-check:
  - `bunx tsc --noEmit`
  - Result: passed.

## Post-Verification Fix (status filter × Postgres partial-LIKE crash)

- Symptom reported after the admin UX smoke: applying the Status filter on `/products` wiped the toolbar down to the search input + Apply button. All three filters (SKU, Status, Store) disappeared.
- Root cause (pre-existing, surfaced by this slice's verification): `Product::COL_STATUS` was registered in `QueryBuilder::for(Product::class)->allowedFilters([...])` as a bare string. Spatie's default is `AllowedFilter::partial()`, which emits `where LOWER("products"."status") LIKE %v%`. Postgres rejects `LOWER(<integer>)` (no function signature matches) — the `status` column is integer, enum-cast `ProductStatus: int`. The thrown `QueryException` hits the controller's `catch (Exception)`, which returns `{ metaData: { error: "An error occurred while fetching products" } }` with no `data.payload.table`. The Next.js page's fallback `table ?? { ..., filters: [] }` then renders an empty filter array.
- Why backend tests hadn't caught it: `phpunit.xml` pins `DB_CONNECTION=sqlite` `DB_DATABASE=:memory:`. Sqlite silently coerces integer → text for `LOWER()` and returns rows. Only Postgres is strict.
- Log confirmation: `storage/logs/laravel-2026-04-23.log` contains multiple `QueryException` lines with `LOWER("products"."status") LIKE %4%` / `%0%`, one of them co-emitted with `store_uuid = <uuid>` — proving the failure fires both on status-only and store-AND-status combined.

### Fix

- `bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php` — replaced `Product::COL_STATUS` with `AllowedFilter::exact(Product::COL_STATUS)` inside the `allowedFilters([...])` call. Neighboring `ProductImportController` was already on the same pattern (`AllowedFilter::exact(ProductImport::COL_STORE_UUID)`), so this is convention parity, not a new pattern.
- `bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php` — added `it filters product index by exact status without crashing the table meta envelope`. Asserts the index still returns 200 with `data.payload.table.filters` populated when `filter[status]=<int>` is applied, and that only the status-matching product is returned. Test comment names the Postgres-specific constraint, because sqlite alone cannot discriminate partial-vs-exact semantics on a single-digit int column.

### Verification (fix)

- `pint Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php` — passed (one auto-style fix: test file imports).
- `php artisan test --filter=ProductStoreOwnershipEnforcementTest` — 12 passed / 36 assertions (up from 11 / 29).
- `php artisan octane:reload` — workers reloaded; the fix is live in the dev environment.

## Residue Audit

- No new `TODO` / `FIXME` markers or placeholder routes were introduced in the touched files.
- No orphan helper or schema was left unreferenced in this slice.

## Residual Risk

- Browser smoke not yet run on admin-host `/products`, the async picker popover interaction, or admin product create/edit/view navigation after the `requireVendorStoreGuard` widening.
- Two latent partial-LIKE-on-non-text-column defects remain in the same `allowedFilters([...])` block, deliberately out of scope for this slice because neither is reachable from the current table meta UI:
  - `'category_id'` — products has no `category_id` column (categories live in a pivot). Any `?filter[category_id]=...` emits `LOWER("products"."category_id")` and 500s on Postgres.
  - `BaseModel::COL_DELETED_AT` — partial LIKE on a timestamp column; same failure mode. Unknown if any legitimate caller consumes it; candidate for removal.
  - Both should be converted to `AllowedFilter::exact()` or dropped from the list when the scope permits.
