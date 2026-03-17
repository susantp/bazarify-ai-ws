# Task
Store-scoped product and order authority cleanup: dev mode recovery

## Summary
- restored the backend dev workflow to bind-mounted source instead of image-only code
- preserved the user’s authority-cleanup code changes
- discarded the temporary Docker/compose experiment because it was blocking normal backend iteration
- kept targeted dev-only adjustments that proved necessary for a stable local workflow:
  - `frankenphp` bind host uses `0.0.0.0`
  - service entrypoint uses explicit array form
  - `frankenphp` memory limit increased from `350m` to `1536m`
  - PHP CLI/runtime memory limit increased to `512M`
  - Xdebug is installed but disabled by default, with `start_with_request=trigger`

## What Was Restored
- `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`
  - restored `${API_SRC}:/app` bind mount
  - removed the blocking `composer install && ...` startup chain
  - switched the dev bind host to `0.0.0.0`
  - switched to explicit array-form entrypoint for `octane:frankenphp`
  - raised `mem_limit` to keep Octane and focused test commands alive
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Dockerfile`
  - restored original worker count
- `/Users/apache/techbizz/bazzarify-docker/src/backend/dev.Dockerfile`
  - removed the temporary `COPY . .` and `composer install`
  - added explicit `memory_limit = 512M` for dev PHP runtime
- `/Users/apache/techbizz/bazzarify-docker/src/backend/conf.d/xdebug.ini`
  - changed from always-on debugging to trigger-based debugging
  - disabled default Xdebug mode so normal Octane/test execution is not forced through debugger connection attempts
- `/Users/apache/techbizz/bazzarify-docker/src/backend/.dockerignore`
  - restored original `tests/` ignore behavior because root tests are available again through the bind mount
- `/Users/apache/techbizz/bazzarify-docker/src/backend/tests/Pest.php`
  - restored the original module path globs

## Verification
- rebuilt and recreated `frankenphp` with the restored compose path
- confirmed the live service responds on `http://127.0.0.1:8081/health`
- confirmed the live container sees bind-mounted backend code under `/app`
- confirmed the updated product model file is visible inside the container
- confirmed the stable focused-test fallback path:
  - `docker compose ... run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test ...'`
- resumed blocked focused checks:
  - `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php` passed after fixing a real `ProductStatus` import regression
  - `Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php` passed

## Remaining Constraint
- in this Desktop/Codex environment, `docker compose ... exec frankenphp php artisan ...` can still destabilize the long-lived service shell path
- the stable workaround is to use one-off `docker compose ... run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan ...'` for focused backend tests
- the dev-mode block that prompted this recovery is fixed because the service is healthy again and focused tests are unblocked
