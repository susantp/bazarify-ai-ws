# Product Bulk Import — Fail-Closed Contract + Brain Governance (Implementation)

## Context

Two linked defects surfaced on the production `/product-imports` upload path after the "Path to Flawless" round landed:

1. **`PathPrefixedAdapter` not found.** The `imports` disk in [bazzarify-docker/src/backend/config/filesystems.php](../../bazzarify-docker/src/backend/config/filesystems.php) declared a `prefix` key. Laravel only wires `League\Flysystem\PathPrefixing\PathPrefixedAdapter` when the optional `league/flysystem-path-prefixing` composer package is present; this project does not require it. Every sibling disk (`product-images`, `category-images`, `brand-images`, `profile-images`, `slider-images`, `category-icons`) uses `root` alone — the `imports` disk diverged from the in-repo convention for no domain reason.
2. **Half-state DB row.** [ProductImportController::store()](../../bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php) previously created the `product_imports` row first, then wrote the two files, then back-filled paths. When the disk write threw (exactly what defect 1 caused), the orphan row still held the store's concurrency slot, was invisible to the reaper (wrong status) and to the purge command (no `finished_at`). The vendor saw "upload failed" but could not retry.

The user's framing made defect 2 the structural lesson: every user-initiated multi-step mutation must resolve to *fully succeeded* or *nothing happened* — never a partial state the UI has to explain.

## Brain governance (workspace repo)

Persisted so no future agent repeats either mistake.

- [MEMORY/invariants.md](../MEMORY/invariants.md) — added `## User-Visible Atomicity (2026-04-20)` with one top-level invariant and three bullets:
  - **Fail-closed user contract** — multi-step writes resolve to fully-succeeded or nothing-happened; partial state is a defect.
  - **Corollary - premature persistence** — DB record must not be written before all side effects it references have committed; row-first flows must stay safe against mid-sequence crashes (dedicated staging status, purge and reaper paths, concurrency guards that see the status).
  - **Corollary - convention divergence** — before adding a new framework/library feature for a concern that already exists, mirror the dominant in-repo shape; a new key absent from every sibling is a red flag requiring written justification.
  - **Three-interleaving verification** — every user-facing failure path must be validated against before-first-side-effect, between-side-effects, and after-all-side-effects-before-DB-commit.
- [AGENTS.md](../AGENTS.md) — added two enforcement bullets under `Operating Rules`: (a) verify the fail-closed contract across all three crash interleavings before shipping any user-initiated multi-step write; (b) grep sibling config entries before adding a new resource entry (filesystem disk, queue, cache store, etc.) and conform to the dominant shape.
- [MEMORY/distilled/vendor-store-and-product-ownership.md](../MEMORY/distilled/vendor-store-and-product-ownership.md) — extended the "Bulk Product Import Operational Invariants" block with two worked-example lines: (a) the upload is fail-closed — failed write must not leave a DB row or a reserved concurrency slot; (b) the `imports` disk config must mirror sibling image disks and must not introduce a `prefix` key.

## Code fix (sibling `bazzarify-docker`)

### `config/filesystems.php`

Dropped the `prefix` line and the `PRODUCT_IMPORT_PREFIX` env. `PRODUCT_IMPORT_ROOT` default (`storage_path('app/product-imports')`) was already correct. The disk is now a near-clone of `product-images`; the optional `league/flysystem-path-prefixing` package is no longer needed.

### `ProductImportController::store()`

Rewrote as files-first-then-row. Sketch:

```php
$importUuid = (string) Str::uuid7();
$directory = $importUuid;
$sourcePath = null;

try {
    $sourcePath = $csvFile->storeAs($directory, 'products.csv', ['disk' => $disk]);
    $imageArchivePath = $archiveFile->storeAs($directory, 'images.zip', ['disk' => $disk]);
} catch (Throwable $e) {
    $this->sweepFailedUploadDirectory($disk, $directory, $e);
    throw $e;
}

if (!is_string($sourcePath) || $sourcePath === '' || !is_string($imageArchivePath) || $imageArchivePath === '') {
    $this->sweepFailedUploadDirectory($disk, $directory, null);
    throw ValidationException::withMessages([...]);
}

$import = DB::transaction(fn () => ProductImport::query()->forceCreate([
    BaseModel::COL_PRIMARY_UUID => $importUuid,
    // ... all other fields ...
]));
```

Notes:

- The uuid is pre-allocated (`Str::uuid7()`) so the on-disk directory path is deterministic before any DB state exists.
- `forceCreate` is required because `uuid` is intentionally not in `ProductImport::MODEL_FILLABLE`; without `forceCreate`, mass-assignment would drop the pre-allocated uuid and `HasUuids` would generate a different one, breaking the directory-to-row correspondence. This is the correct use of `forceCreate`: bypass a mass-assignment guard for a server-derived, non-user-supplied column.
- `sweepFailedUploadDirectory()` is best-effort: it calls `Storage::disk($disk)->deleteDirectory($directory)` and logs but swallows any cleanup failure so the original cause still reaches the caller (diagnostic-trail invariant).
- The existing `COL_SOURCE_PATH = ''` purge semantic in [PurgeProductImportArtifacts](../../bazzarify-docker/src/backend/Modules/ProductManagement/app/Console/Commands/PurgeProductImportArtifacts.php) stays correct. It now has a single meaning: "artifacts purged post-terminal-state." Upload-failed rows no longer exist at all.

## Regression tests (sibling repo)

Two new Pest cases in [ProductImportControllerTest.php](../../bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php):

- `it does not create a ProductImport row when the CSV upload fails mid-flight` — injects a Mockery `FilesystemAdapter` that throws on `putFileAs`, asserts HTTP 500, zero `product_imports` rows, and that a subsequent well-behaved upload succeeds (proving the store's concurrency slot was not reserved). Also asserts `deleteDirectory` was invoked.
- `it does not create a ProductImport row when the ZIP upload fails after the CSV landed` — injects a `FilesystemAdapter` that succeeds on the first `putFileAs` and throws on the second, asserts the same three invariants, and additionally asserts that both writes were attempted (`callCount === 2`) and that `deleteDirectory` was invoked so the already-written CSV is swept.

## Diff surface

- `bazarify-ai-ws/MEMORY/invariants.md` — additive
- `bazarify-ai-ws/AGENTS.md` — additive (two bullets)
- `bazarify-ai-ws/MEMORY/distilled/vendor-store-and-product-ownership.md` — additive (two bullets under existing bulk-import block)
- `bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-path-to-flawless-verification.md` — prepended `Superseded-in-part` banner
- `bazzarify-docker/src/backend/config/filesystems.php` — removed `prefix` key from `imports` disk
- `bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php` — rewrote `store()`, added `sweepFailedUploadDirectory()`
- `bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php` — two new regression cases

## Out of scope

- Retry / client-duplicate-submit idempotency — covered by the existing `assertNoActiveImportForStore()` concurrency guard.
- S3 server-side cleanup races (a failed `deleteDirectory` after a failed upload leaves stale objects) — logged as best-effort; covered by the existing diagnostic-trail invariant.
- The preflight CSV parser still buffering rows in memory — intentional (needs cross-row duplicate detection); unchanged.
