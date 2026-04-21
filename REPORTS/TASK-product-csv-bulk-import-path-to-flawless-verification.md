> **Superseded-in-part (2026-04-20).** The upload-ordering, filesystem-config, and related invariants documented here have been superseded by the fail-closed-contract work. See [TASK-product-csv-bulk-import-fail-closed-implementation.md](./TASK-product-csv-bulk-import-fail-closed-implementation.md) and [TASK-product-csv-bulk-import-fail-closed-verification.md](./TASK-product-csv-bulk-import-fail-closed-verification.md). All other Chunks A–F findings below remain authoritative.

# Product Bulk Import — "Path to Flawless" Verification

Covers Chunks A–F from [TASK-product-csv-bulk-import-path-to-flawless-implementation.md](./TASK-product-csv-bulk-import-path-to-flawless-implementation.md).

## Automated

- `Modules/ProductManagement` Pest suite executed inside the frankenphp container:

```
docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec -T frankenphp ./vendor/bin/pest Modules/ProductManagement
```

Result: **79 tests, 350 assertions, 0 failures**.

Notable feature cases (file `Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`):

- `it rejects bulk imports submitted without a ZIP image archive` (Chunk B strict-all contract)
- `it creates a staged product import for an authoring-ready vendor store` (Chunk A — now asserts files on the `imports` disk, not `local`)
- `it blocks a second bulk import while another one is still active for the same store` (Chunk C concurrency guard)
- `it cancels an uploaded import and releases the store for a new import` (Chunk C cancel + concurrency interaction)
- `it refuses to cancel imports that are already in a terminal state` (Chunk C terminal-state refusal)
- `it streams an error-report CSV for invalid rows` (Chunk D)
- `it re-runs validation cleanly after a previous preflight without unique-index collisions` (Chunk C — soft-delete fix)
- `it creates bulk-imported products in DRAFT status` (Chunk B.9 — makes the DRAFT invariant explicit at the processor boundary, not just a default inside `ProductCreateData`)
- `it marks a product import as FAILED via the ProcessProductImportJob::failed hook` (Chunk C — direct unit test of the OOM / SIGTERM recovery hook)
- `it reaps product imports stuck in PROCESSING beyond the wall-clock budget` (Chunk C — exercises `ReapStuckProductImports` command end-to-end)
- `it purges retained CSV/ZIP artifacts for aged non-success imports` (Chunk E — exercises `PurgeProductImportArtifacts` command against the `imports` disk)

## Manual / code-level

- `docker compose -f .../docker-compose.yaml config` shows `PHP_POST_MAX_SIZE` and `PHP_UPLOAD_MAX_FILESIZE` raised for frankenphp and queue-worker, both pointed at the same `imports` disk config.
- Scheduled tasks registered in `ProductManagementServiceProvider::registerCommandSchedules`:
  - `product-imports:reap` every 15 min (`withoutOverlapping`, `onOneServer`)
  - `product-imports:purge` daily at 03:00 (`withoutOverlapping`, `onOneServer`)
- `EnsureAcceptJson` middleware only bypasses JSON negotiation when the path ends with `/error-report`, so no broader attack surface was opened.
- `ProductImportProcessor::process` calls `deleteSourceArtifacts` + `cleanupLocalExtractionDirectory` on `COMPLETED` imports; other terminal states keep artifacts for later debugging but are purged by the scheduled command after 30 days.

## Gap closure — round 2

Three deliberate deviations flagged in the first pass have now been closed:

- **Processor row streaming** — `ProductImportProcessor::process` no longer loads all rows into memory via `get()`. It now uses `chunkById(500)` over `product_import_rows` ordered by `row_number`, buffering a single `import_key` group at a time. Peak memory is bounded by the largest group, not the total import size.
- **Per-row extracted temp cleanup** — `prepareArchiveIndex` deletes the locally materialized ZIP copy immediately after extraction, and the processor now maintains a per-filename reference count (built via `cursor()` so it stays O(1) per row in memory) and unlinks each extracted file the moment its last consuming group has been processed. The whole-directory cleanup at completion remains as a belt-and-suspenders safety net.
- **Explicit DRAFT at the processor boundary** — `buildCreatePayload()` now sets `'status' => ProductStatus::DRAFT->value` explicitly, covered by the new `it creates bulk-imported products in DRAFT status` test. The default inside `ProductCreateData::toModelAttributes()` is still DRAFT, but the intent is now visible at the import seam and cannot silently shift if that default changes later.

## Known Follow-ups

- Production deployment must set `PRODUCT_IMPORT_DRIVER=s3` plus the AWS envs on both frankenphp and queue-worker.
- Preflight validation (`ProductImportPreflightValidator::parseCsv`) still collects all rows into an array in memory. Cross-row validation (duplicate SKUs, contiguous import keys) needs the full set, so this is intentional, but for >100k-row imports a two-pass streaming variant would reduce peak RAM further.
