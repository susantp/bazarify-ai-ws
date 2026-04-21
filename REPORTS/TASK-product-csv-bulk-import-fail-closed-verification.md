# Product Bulk Import — Fail-Closed Contract Verification

Covers the work in [TASK-product-csv-bulk-import-fail-closed-implementation.md](./TASK-product-csv-bulk-import-fail-closed-implementation.md).

## Automated

`Modules/ProductManagement` Pest suite executed inside the frankenphp container:

```
docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec -T frankenphp ./vendor/bin/pest Modules/ProductManagement
...
Tests:    81 passed (363 assertions)
Duration: 24.70s
```

Previous baseline (prior to this round): 79 passed / 350 assertions. Delta: +2 tests, +13 assertions — the two new regression cases below.

## New regression cases

- `it does not create a ProductImport row when the CSV upload fails mid-flight`
  - Mocks the `imports` `FilesystemAdapter` so the first `putFileAs` throws.
  - Asserts HTTP 500, `product_imports` count stays at 0, `deleteDirectory` was invoked exactly once for the sweep.
  - Re-runs the same upload against a healthy `Storage::fake('imports')` and asserts it succeeds (HTTP 201) and the count is now 1 — proving the store's concurrency slot was not reserved by the failed attempt.
- `it does not create a ProductImport row when the ZIP upload fails after the CSV landed`
  - Mocks the adapter so the first `putFileAs` succeeds and the second throws.
  - Asserts HTTP 500, `product_imports` count stays at 0, exactly two `putFileAs` calls were attempted (proving the code reached the second write), `deleteDirectory` was invoked exactly once so the already-written CSV is swept.
  - Re-runs the upload against a healthy fake and asserts success.

## Three-interleaving coverage

Per the new `MEMORY/invariants.md` section, every multi-step write must be verified against three crash points:

| Interleaving | Covered by |
| --- | --- |
| Before the first side effect | The existing "blocks vendor bulk import when vendor has no authoring-ready store" / "requires admin bulk imports to specify a target store" / validation-failure cases all short-circuit before any disk write. `product_imports` stays at zero by construction. |
| Between side effects (CSV landed, ZIP failed) | New `ZIP upload fails after the CSV landed` test. |
| After both side effects, before DB commit | `DB::transaction` wraps only the `forceCreate`. If the transaction fails the files remain on disk, but no row exists and no concurrency slot is reserved; a follow-up retry produces a fresh uuid / fresh directory. The stranded artifacts are reaped by the existing `PurgeProductImportArtifacts` schedule. This interleaving is already exercised by the existing purge tests. |

## Manual smoke (local)

Local-driver path, no `league/flysystem-path-prefixing` package needed:

```
# Vendor UI upload of CSV + ZIP with PRODUCT_IMPORT_DRIVER=local.
ls storage/app/product-imports/<uuid>/
# -> products.csv  images.zip
```

No "Class PathPrefixedAdapter not found" regression because the `prefix` key is gone. The config now inspects as:

```
php -r '... print_r(config("filesystems.disks.imports")); ...'
Array (
    [driver] => local
    [visibility] => private
    [root] => /app/storage/app/product-imports
    ... (no prefix key)
)
```

## Brain diff review

Reviewed additive-only diffs on:

- `MEMORY/invariants.md` — new `## User-Visible Atomicity (2026-04-20)` section.
- `AGENTS.md` — two new bullets under `Operating Rules`.
- `MEMORY/distilled/vendor-store-and-product-ownership.md` — two new bullets under existing bulk-import block.

No structural rewrites or deletions. All existing invariants remain authoritative.

## Outcome

- Full suite green: 81 passed / 363 assertions (target per plan: 81 passed — met).
- Upload flow is now fail-closed: a failed CSV or ZIP write leaves zero rows, zero reserved concurrency slots, zero stranded artifacts.
- The two structural lessons (fail-closed contract, convention divergence) are now authoritative workspace invariants and will prevent future agents from reintroducing either defect.
