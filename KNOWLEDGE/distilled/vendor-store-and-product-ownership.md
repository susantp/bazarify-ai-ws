# Domain
Vendor Store And Product Ownership

## Summary
Vendor product behavior is store-scoped and backend-owned. The API is the authority for ownership, policy enforcement, category assignment, and SKU allocation rules; vendor UI should enforce UX preconditions but must not become the business authority.

## Architectural Invariant
- Product ownership is derived from authenticated vendor store context on the backend.
- Category assignment validity is enforced against store-assigned categories.
- Initial vendor category entitlement may be bootstrapped from a typed onboarding category set, but runtime authority remains `store_categories`.
- Onboarding category sets are curated by superadmin per store type and apply to future stores by default; existing stores change only through the explicit additive bulk-apply tool.
- Store ownership and category scope are authorization dimensions; SKU identity has separate canonical rules.
- Frontend store guards are UX protections only; backend policy remains the mutation authority.
- Product-authoring readiness requires runtime category assignment, not just store existence.

## Common Failure Modes
- Product visibility or mutation logic fragmented across user-scoped checks instead of store authority.
- Vendor category selection showing global categories when store-assigned categories should be enforced.
- UI allowing navigation into flows that backend policy will later reject.
- No-store product-authoring access bypassing store setup because guard behavior is host-scoped instead of capability-scoped.
- New-store onboarding requiring later manual category sync before product authoring can begin.
- Existing stores missing onboarding defaults being mutated implicitly instead of through explicit admin preview/apply flow.
- Legacy zero-category stores being treated as product-authoring-ready because UI only checks store existence.
- Existing variant hydration/editing depending on formatting-dependent keys rather than stable draft identity.
- Variant SKU generation drifting out of sync between payload generation and backend validation.

## Affected Repositories Or Modules
- `backend` sibling (`/Users/apache/techbizz/bazzarify-docker/src/backend`)
  - `Modules/ProductManagement/**`
  - `Modules/Vendor/**`
- `bazzarify-vendor`
  - `src/modules/product.management/**`
  - `src/modules/vendor/**`
  - `src/app/(auth)/products/**`

## Implementation Anchors
- Backend ownership authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreTypeController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/AdminStoreOnboardingController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Services/StoreOnboardingCategorySetResolver.php`
- Backend persistence and assignment foundation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/Store.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/StoreType.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/StoreOnboardingCategorySet.php`
- Vendor UX boundary:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/category.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-required/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-remediation/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/registration/SetBusinessAndEmailForm.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/variantDraft.ts`

## Bulk Product Import Operational Invariants
- Bulk import is backend-owned domain logic; vendor UI only uploads the CSV+ZIP package, renders preflight feedback, and polls progress.
- The `/product-imports` upload is a fail-closed multi-step write: both CSV and ZIP artifacts must land on disk before the `ProductImport` row is created. A failed upload must not leave a DB row, must not reserve the store's concurrency slot, and must not require manual cleanup. See `KNOWLEDGE/INVARIANTS.md#user-visible-atomicity-2026-04-20`.
- The `imports` filesystem disk config mirrors sibling image disks (`product-images`, `category-images`, `brand-images`, etc.) and must not introduce a `prefix` key or any other option not present on those siblings. Declaring `prefix` would require the optional `league/flysystem-path-prefixing` composer package; the in-repo convention solves the same namespacing need via `root` for local and the bucket root for S3.
- The `/product-imports` concurrency guard (one active import per store) is paired with a first-class management surface (`/products/imports` list + detail + cancel on the vendor frontend; role-scoped index on the backend). Vendors resume active imports from the list; the 422 concurrency-conflict payload embeds `active_import.uuid` so the upload screen redirects directly to the in-flight detail view without a second round trip. See `KNOWLEDGE/INVARIANTS.md#user-visible-atomicity-2026-04-20` (recoverable-dead-ends corollary).
- The CSV contract in `Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php` is the single source of truth; every field is required and a ZIP image archive is mandatory. The canonical single-product creation flow never supports brand, so bulk import must not carry a `brand_slug` column either.
- Uploaded artifacts are stored on a dedicated `imports` filesystem disk (driver chosen via `PRODUCT_IMPORT_DRIVER`, default `local`, production `s3`). Both frankenphp (web) and queue-worker services must point at the same remote disk in production — do not rely on a local bind mount that only the web container can see.
- PHP upload limits (`PHP_POST_MAX_SIZE`, `PHP_UPLOAD_MAX_FILESIZE`) must be large enough to accept the CSV plus a 50 MB ZIP.
- Only one import per store may occupy an active lifecycle status (`UPLOADED` / `VALIDATING` / `READY` / `PROCESSING`). Trying to start a second one returns 422 on `store_uuid` with a conflict message; actors release the slot by finishing, failing, or cancelling.
- `product_import_rows` has a unique index on `(product_import_uuid, row_number)` that ignores `deleted_at`. Revalidation must use `forceDelete()` on prior rows before re-inserting; a soft delete would collide.
- Processing counters (`total_rows`, `valid_rows`, `invalid_rows`, `processed_rows`, `succeeded_rows`, `failed_rows`) are reconciled from `product_import_rows` at the end of processing so crashes can never leave drifted counters on the parent `product_imports` row.
- `ProcessProductImportJob::failed()` must mark the import as `FAILED` on OOM / SIGTERM; the `product-imports:reap` command is the last-resort safety net for imports stuck in `PROCESSING` or `VALIDATING` past their wall-clock budget.
- `COMPLETED` imports delete their CSV/ZIP and local extraction directory inline. `FAILED` / `COMPLETED_WITH_ERRORS` / `CANCELLED` imports retain artifacts for debugging and are purged after 30 days by `product-imports:purge`. The purge blanks `source_path` to `''` (empty string) rather than null because the column is NOT NULL at the schema level.
- Bulk-imported products must land as `ProductStatus::DRAFT` so vendors review them before publishing. `ProductImportProcessor::buildCreatePayload()` sets `status` explicitly; do not remove this and rely only on the `ProductCreateData` default.
- `ProductImportProcessor::process` streams rows via `chunkById` over `row_number` and buffers a single `import_key` group at a time — groups are contiguous by preflight invariant, so peak RAM scales with the largest group, not the whole import.
- After extracting the image ZIP, the processor drops the locally materialized ZIP copy and tracks per-filename reference counts across all groups. Each extracted temp file is unlinked as soon as its last consuming group has been processed, so PROCESSING disk footprint stays bounded even for long imports.
- Vendors access per-row error details via `GET /product-imports/{uuid}/error-report`, which streams a CSV with the original headers plus an `_errors` column. The `EnsureAcceptJson` middleware is narrowly relaxed only for paths ending in `/error-report`.
- Frontend polling uses exponential backoff (2s → 10s, factor 1.5) and surfaces a stuck warning past ~10 minutes; terminal statuses (`completed`, `completed_with_errors`, `failed`, `cancelled`) stop polling.

## Source References
- `MEMORY/behavioral-inconsistencies/store-ownership-current-state-report-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-assignment-current-state-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-2-enforcement-implementation-2026-02-23.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-sku-hard-enforcement-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-global-sku-correction-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/vendor-product-store-guard-and-auth-layout-hydration-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/vendor-store-guard-and-cookie-hydration-implementation-2026-02-22.md`
- `KNOWLEDGE/INVARIANTS.md`
- `MAP/behavior-map.md`
- `REPORTS/TASK-product-csv-bulk-import-roadmap.md`
- `REPORTS/TASK-product-csv-bulk-import-path-to-flawless-implementation.md`
- `REPORTS/TASK-product-csv-bulk-import-path-to-flawless-verification.md`
