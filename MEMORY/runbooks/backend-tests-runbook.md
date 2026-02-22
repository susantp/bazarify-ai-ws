# Backend Tests Runbook

Date: 2026-02-23

## Canonical Command
From `/Users/apache/techbizz/bazzarify-docker/src/backend` run:

```bash
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test -vvv
```

## Why This Is Deterministic
- `phpunit.xml` now enforces test-only runtime settings:
  - `memory_limit=1024M`
  - `XDEBUG_MODE=off`
- This avoids CLI test memory crashes (`Allowed memory size of 128M exhausted`) without changing production php.ini/runtime limits.

## Quick Diagnostics
```bash
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php -i | grep -i memory_limit
docker compose -f ../../docker-compose-dev.yaml exec frankenphp sh -lc 'php -m | grep -i xdebug || true'
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test tests/Architecture -vvv
```

## Current Baseline Outcome
- Latest full run: `80 passed, 3 skipped, 0 failed`.
- Duration observed: ~24 seconds.
