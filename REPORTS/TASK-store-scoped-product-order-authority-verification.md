# Task
Store-scoped product and order authority cleanup: verification

## Backend Verification
- stable verification path in this Desktop environment:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test ...'
```

- passed:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php --compact'
```

Result:
- `5 passed (17 assertions)`

- passed:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php --compact'
```

Result:
- `1 passed (3 assertions)`

- passed:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php --compact'
```

Result:
- `1 passed (9 assertions)`

## Vendor Verification
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`
- targeted ESLint on touched product files completed with only the existing baseline warning:
  - `baseline-browser-mapping` is stale
- targeted ESLint on the touched vendor product/order schema files completed with only the same baseline warning

## Runtime / Dev Environment Verification
- dev-mode recovery succeeded enough to unblock this slice:
  - bind-mounted backend source is restored
  - focused backend tests are runnable again through one-off `compose run`
- the long-lived `frankenphp` service path is still less trustworthy than the one-off test runner in this Desktop environment
- `docker compose ... exec frankenphp php artisan octane:reload` was attempted after the backend changes, but the live service reported `Octane server is not running` while the container remained in a health-starting/resetting state
- for this slice, backend correctness verification is therefore anchored on focused one-off test runs, not on repeated `docker exec ... php artisan ...`

## Real Regression Found During Verification
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - missing `ProductStatus` import caused one resumed product test to fail with `500`
  - fixed and reverified within this slice
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
  - initial test draft incorrectly relied on global Pest helpers and `OrderFactory` auto-generated items
  - corrected to use `$this->...` test methods and an explicitly constructed order so the focused assertion reflects store-scoped authority rather than harness noise
