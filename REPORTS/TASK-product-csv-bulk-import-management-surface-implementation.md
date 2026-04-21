# Bulk Import Management Surface + Idempotency — Implementation

## Scope

Converted the "import in progress" dead-end into a first-class management surface and added Stripe-style idempotency to the upload endpoint, aligned with the brain invariants around recoverable dead-ends and no silent auto-heal.

## Brain Updates

- `MEMORY/invariants.md` — extended the User-Visible Atomicity section with two corollaries: "recoverable dead-ends" and "no silent auto-heal".
- `AGENTS.md` — added Operating Rules bullet: a guard is a defect if it blocks a user without a discovery payload and a reachable UI surface to act on.
- `MEMORY/distilled/vendor-store-and-product-ownership.md` — documented the `/product-imports` concurrency guard / management surface pairing and the `active_import.uuid` 422 payload contract.

## Backend (bazzarify-docker)

- `Modules/ProductManagement/routes/api.php`
  - `GET product-imports` (index, scoped + filterable).
  - `GET product-imports/active` (single active import for a store).
  - `POST product-imports` now runs through `IdempotencyKey` middleware.
- `Modules/ProductManagement/app/Models/ProductImport.php`
  - `scopeForActor` mirrors `Order::scopeForActor`: super-admin/admin see all, vendor sees only their store.
  - `scopeCreatedBetween` added for date-range filters.
- `Modules/ProductManagement/app/Policies/ProductImportPolicy.php`
  - `viewAny` added for listing.
- `Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php`
  - `index` built on `spatie/laravel-query-builder` (status, store_uuid, date-range, filename search) with `tableMeta` payload for the frontend table.
  - `active` endpoint that resolves the target store (vendor auto, admin via `store_uuid`).
  - Concurrency guard now throws an `HttpResponseException` carrying `metaData.error.active_import = { uuid, status }` so callers can redirect instead of dead-ending. `ValidationException::withMessages` was rejected because it flattens nested arrays.
- `Modules/ProductManagement/app/Http/Middleware/IdempotencyKey.php` (new)
  - Stripe semantics: `Idempotency-Key` UUID header, 24h `Cache::remember` of 2xx responses, retries after 4xx/5xx proceed normally, malformed keys return 400.
- `Modules/ProductManagement/app/Services/Dictionary.php`
  - Added `IDEMPOTENCY_HEADER` constant.
- Tests (`tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`) — 7 new Pest cases:
  - Vendor-scoped list, admin cross-store list with `store_uuid` filter.
  - Concurrency payload exposes `active_import.uuid`.
  - `GET /active` returns the single active import.
  - Idempotency key replay within 24h.
  - Idempotency key does not cache 4xx/5xx (retry proceeds normally).
  - Malformed `Idempotency-Key` rejected with 400.
- `makeAuthoringReadyVendor` helper randomizes `stores.phone` to avoid unique constraint collisions across tests; all manual `forceCreate` calls now set `source_disk = 'imports'`.

## Frontend (bazzarify-vendor)

- Routes (`modules/product.management/config/routes/product.ts`)
  - `importIndex` → `/product-management/product-imports`.
  - `importActive` → `/product-management/product-imports/active`.
- Schemas (`modules/product.management/schemas/ProductImportSchema.ts`)
  - `ProductImportTableFilterSchema`, `ProductImportTableMetaSchema`, `ProductImportListPayloadSchema`, `ProductImportActivePayloadSchema`, `ProductImportActiveImportErrorSchema` plus matching `TProductImport*` exports.
- Actions (`modules/product.management/actions/import.ts`)
  - `actionCreateProductImport` now accepts an `idempotencyKey`, sends the `Idempotency-Key` header, and on concurrency 422 returns `{ redirectTo, activeImportUuid }` so the client can push to the in-flight import.
  - Added `actionGetProductImports`, `actionGetActiveProductImport`, `actionCancelProductImport`.
- Components
  - `ProductImportUploadForm.tsx` (new) — upload-only surface; mints an idempotency key, redirects to `/products/imports/:uuid` on success and on concurrency conflict.
  - `ProductImportDetailScreen.tsx` (new) — status, progress, actions (Validate / Process / Cancel), validation review, processing result, polling-with-backoff + stuck warning, error-report download.
  - `ProductImportsServerTable.tsx` (new) — server-driven listing with cancel and error-report actions; adds a Store column when the viewer has cross-store authority.
  - Old `ProductImportScreen.tsx` deleted.
- Pages
  - `/products/imports/page.tsx` — list (admin cross-store Store column driven off auth user roles).
  - `/products/imports/new/page.tsx` — upload; pre-checks `/active` and redirects with `?resumed=1` when the store already has an in-flight import.
  - `/products/imports/[uuid]/page.tsx` — detail page (shows resumed banner when applicable).
  - `/products/import/page.tsx` — thin 308 redirect to `/products/imports/new` for backward compatibility.
  - `/products/page.tsx` "Bulk Import" link retargeted to `/products/imports/new`.
- Sidebar — added "Product Imports" entry pointing at `/products/imports` for both admin and vendor navigations.

## Verification

- `npx tsc --noEmit` in `bazzarify-vendor` — clean (only the sandbox-induced `tsbuildinfo` EPERM remains).
- Pest feature suite for `ProductImportControllerTest` — 7 new cases passing alongside the pre-existing coverage.

## Follow-ups

- Admin cross-store filtering UI (store typeahead) can be layered on top of the existing filter payload when product wants it; the backend filter is already live.
- A UI surface for scheduled purge / stuck reaper results is not needed yet; existing operational commands remain the authority.
