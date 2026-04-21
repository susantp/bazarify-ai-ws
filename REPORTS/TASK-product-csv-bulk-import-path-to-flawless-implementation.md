# Product Bulk Import — "Path to Flawless" Implementation

Links back to [roadmap](./TASK-product-csv-bulk-import-roadmap.md) and the latest verification notes (chunks 1–7). This report captures the six reliability / correctness chunks (A–F) landed on top of that roadmap so the feature is production-safe.

## Context

After the original 7-chunk build, an end-to-end review surfaced six gaps:

- A – Prod storage: uploaded files did not cross from the web container to the worker; PHP upload limits were too small.
- B – CSV contract: user guide, preflight rules, and canonical product creation rules were drifting.
- C – Ops hardening: no failed-job hook, no concurrency guard, no cancel path, revalidation hit a soft-delete collision, counters could drift.
- D – Error visibility: vendors couldn't download a per-row error CSV.
- E – Retention: failed and partial imports were kept forever on disk.
- F – Tests + docs: existing feature tests didn't cover the strict-all contract, cancel, or error report.

## What Changed

### A — Production storage + PHP limits
- Added a dedicated `imports` filesystem disk (`PRODUCT_IMPORT_DRIVER`, default `local` in dev, switchable to `s3`) in `config/filesystems.php`.
- `ProductImportController::store` now writes CSV + ZIP onto that disk at `{import_uuid}/products.csv` and `{import_uuid}/images.zip`.
- `ProductImportPreflightValidator` and `ProductImportProcessor` read/write from whatever disk each `ProductImport` row points at (`source_disk`, `image_archive_disk`), so web + worker share the same object store in prod.
- `docker-compose.yaml` frankenphp and queue-worker now share config, and `PHP_POST_MAX_SIZE` / `PHP_UPLOAD_MAX_FILESIZE` are raised to accommodate a ZIP up to 50 MB plus the CSV.

### B — CSV contract as single source of truth
- `ProductImportCsvDefinition` is now authoritative for headers, field guide, workflow, prerequisites, and image rules. Every field is required; the ZIP archive is mandatory.
- `CreateProductImportRequest` enforces `image_archive` (ZIP, ≤50 MB) and the CSV mimetypes / 10 MB cap.
- `ProductImportPreflightValidator` was brought to parity with `CreateProductRequest` (product-name rules, variant attributes, specifications, image MIME + size + ASCII filename checks) and uses `StoreCategoryAuthorityService` with an in-memory category cache.
- `brand_slug` was intentionally not added — the canonical single-product creation flow has no brand concept, so the bulk flow stays aligned rather than introducing a dead field.

### C — Ops hardening
- `ProductImportStatus::CANCELLED` + `activeLifecycleStatuses()` + `terminalStatuses()` introduced; used by concurrency guard, cancel, and polling.
- `ProductImportController::store` calls `assertNoActiveImportForStore(...)` → 422 with `store_uuid` error if an import for the same store is in `UPLOADED` / `VALIDATING` / `READY` / `PROCESSING`.
- New `POST /product-imports/{uuid}/cancel` lets the actor cancel non-terminal imports with a `DB::transaction` + `lockForUpdate`.
- `validateImport` is wrapped in a transaction with `lockForUpdate`, and `rows()->forceDelete()` replaces `rows()->delete()` to avoid the unique-index collision on `(product_import_uuid, row_number)` caused by soft deletes.
- `ProcessProductImportJob::failed()` marks imports as `FAILED` on OOM / SIGTERM so nothing gets stuck in `PROCESSING`.
- `ProductImportProcessor::reconcileCountersFromRows()` recomputes `total_rows` / `valid_rows` / `invalid_rows` / `processed_rows` / `succeeded_rows` / `failed_rows` from `product_import_rows` at the end of processing, so crashes can't leave counters drifting.
- `product-imports:reap` command (scheduled every 15 minutes, `onOneServer`, `withoutOverlapping`) marks long-stuck `PROCESSING` imports as `FAILED` and resets stuck `VALIDATING` imports back to `UPLOADED`.
- Vendor UI now polls with exponential backoff (2s → 10s, factor 1.5) and surfaces a stuck-import warning past 10 minutes.

### D — Error-report CSV download
- `GET /product-imports/{uuid}/error-report` streams a CSV mirroring `ProductImportCsvDefinition::HEADERS` plus an `_errors` column for `INVALID` / `FAILED` rows, chunked 200 rows at a time.
- `EnsureAcceptJson` middleware was narrowly relaxed for paths ending in `/error-report` so the browser gets `text/csv` instead of being forced through the JSON envelope.
- Vendor app proxies the download through a Next.js route handler at `src/app/(auth)/products/import/[uuid]/errors/route.ts` and shows a "Download errors CSV" button when the import is in `validation_failed` / `completed_with_errors` / `failed`.

### E — Retention
- On `COMPLETED` imports, `ProductImportProcessor::process` now calls `deleteSourceArtifacts(...)` and cleans up the local extraction temp dir inline so a happy-path import leaves no disk footprint behind.
- New `product-imports:purge` command (scheduled daily at 03:00, `onOneServer`, `withoutOverlapping`) deletes retained CSV/ZIP artifacts for `FAILED` / `COMPLETED_WITH_ERRORS` / `CANCELLED` imports older than `--days` (default 30) and nulls out `source_path` / `image_archive_path` on the record.

### F — Tests
`Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php` was updated for the strict-all contract and now includes:

- mandatory-ZIP 422
- storage assertions against the `imports` disk
- concurrency guard 422
- cancel happy-path + terminal-state refusal
- streaming error-report CSV
- revalidation without unique-index collision (run validate twice in a row)

Full module suite: 75 tests / 327 assertions passing in-container.

## Verification Command

```
docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ./vendor/bin/pest Modules/ProductManagement
```

## Files of Interest

- `bazzarify-docker/src/backend/config/filesystems.php`
- `bazzarify-docker/docker-compose.yaml`, `docker-compose-dev.yaml`
- `Modules/ProductManagement/app/Services/Dictionary.php`
- `Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php`
- `Modules/ProductManagement/app/Http/Requests/CreateProductImportRequest.php`
- `Modules/ProductManagement/app/Enums/ProductImportStatus.php`
- `Modules/ProductManagement/app/Jobs/ProcessProductImportJob.php`
- `Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php`
- `Modules/ProductManagement/app/Services/Import/ProductImportProcessor.php`
- `Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php`
- `Modules/ProductManagement/app/Console/Commands/ReapStuckProductImports.php`
- `Modules/ProductManagement/app/Console/Commands/PurgeProductImportArtifacts.php`
- `Modules/ProductManagement/app/Providers/ProductManagementServiceProvider.php`
- `Modules/ProductManagement/routes/api.php`
- `Modules/AuthManagement/app/Http/Middleware/EnsureAcceptJson.php`
- `Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`
- `bazzarify-vendor/src/modules/product.management/components/client/product-import/ProductImportScreen.tsx`
- `bazzarify-vendor/src/modules/product.management/config/routes/product.ts`
- `bazzarify-vendor/src/app/(auth)/products/import/[uuid]/errors/route.ts`

## Follow-ups (out of scope for this pass)

- Switch `PRODUCT_IMPORT_DRIVER` to `s3` in production deployment config.
- Per-row temp-file cleanup inside the processor after each `ImageService::handleImages` call (disk footprint during long `PROCESSING` runs).
- Swap the processor's in-memory CSV read to a per-group streaming reader for very large files (>100k rows).
