# PHPUnit Memory Exhaustion + Full Test Stabilization (2026-02-23)

Date: 2026-02-23
Scope: `/Users/apache/techbizz/bazzarify-docker/src/backend`

## Supersedes
- No prior dedicated memory-exhaustion report found.

## Preflight Files Read (names only)
- `invariants.md`
- `behavior-anchors.md`
- `change-log.md`
- `README.md` (INDEX)
- `behavior-map.md`

## Failure Observed
Initial command:
```bash
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test -vvv
```
failed with deterministic memory crash:
- `Allowed memory size of 134217728 bytes exhausted`
- stack included:
  - `/app/vendor/aws/aws-sdk-php/src/S3/BucketEndpointArnMiddleware.php`
  - `/app/vendor/nunomaduro/collision/src/Writer.php`

Runtime evidence at failure time:
- PHP: `8.4.17`
- CLI `memory_limit`: `128M`
- Xdebug module loaded.

## Stabilization Applied (Test-Only)
- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/phpunit.xml`:
  - `<ini name="memory_limit" value="1024M"/>`
  - `<env name="XDEBUG_MODE" value="off"/>`
- This scopes memory uplift to PHPUnit runs only; production runtime configuration was not changed.

## Additional Real Failures Uncovered After Memory Fix
Once memory crash was removed, full suite surfaced real non-memory regressions. These were fixed directly (no skipping/deleting tests):
- Architecture/preset policy violations in legacy controllers and weak hash/random usage.
- ProductManagement create/update payload normalization drift (`sku`/`uuid` contract mismatch).
- Restore pipeline test expectation drift for persisted image filename path.

Primary files adjusted:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/tests/Architecture/ArchTest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Actions/CreateImage.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductCreateData.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Services/CachedQueryService.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/VendorController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Marketing/app/Http/Controllers/MarketingController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/CartController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/factories/OrderFactory.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/Tests/Unit/Services/RestoreProductFromPopulatedTest.php`

## Verification
Final deterministic command:
```bash
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test -vvv
```
Result:
- `80 passed`
- `3 skipped`
- `0 failed`
- exit code `0`

## Root-Cause Reduction Status
- Memory crash root cause (128M CLI + xdebug loaded) is mitigated for test runs in config.
- Additional latent regressions were repaired so suite is actually green, not only memory-stable.

## Follow-ups
- If CI memory pressure remains high, measure with `--profile` and consider module-sharded test jobs; keep behavior identical.
- Keep phpunit memory override scoped to tests only; do not move to production php.ini.
