# Backend Tests Runbook

Date: 2026-02-23

## Canonical Command
From the `backend` sibling root (`/Users/apache/techbizz/bazzarify/src/backend`; see `CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout`) run:

```bash
docker compose -f ../../infra/docker-compose-dev.yaml exec frankenphp php artisan test -vvv
```

## Preferred Workspace-Aware Command Prefix
When running from the broader Bazarify workspace or when the backend directory should not be assumed as cwd, prefer the workspace-resolved container path:

```bash
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp ...
```

Examples:

```bash
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp php artisan test -vvv
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp vendor/bin/pint --test
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp sh -lc 'vendor/bin/phpstan analyse --memory-limit=512M'
```

## Operational Rule
- Backend PHP commands should default to the FrankenPHP container, not host `php`.
- If host `php` is unavailable, that is not a blocker by itself; use the container path above.
- Only use host-level PHP execution when the task explicitly requires it and the environment is known to support it.
- In this Desktop environment, if `docker compose ... exec frankenphp php artisan ...` destabilizes the long-lived `frankenphp` service or exits with `137`, use a one-off runner instead of the live service shell:

```bash
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test ...'
```

- Treat that one-off `run --rm` path as the preferred fallback for focused backend tests during unstable service-shell sessions.
- After backend code changes, reload Octane workers before trusting runtime verification:

```bash
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```

- If working from the `backend` sibling root (`/Users/apache/techbizz/bazzarify/src/backend`), the equivalent relative command is:

```bash
docker compose -f ../../infra/docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```

## Why This Is Deterministic
- `phpunit.xml` now enforces test-only runtime settings:
  - `memory_limit=1024M`
  - `XDEBUG_MODE=off`
- This avoids CLI test memory crashes (`Allowed memory size of 128M exhausted`) without changing production php.ini/runtime limits.

## Quick Diagnostics
```bash
docker compose -f ../../infra/docker-compose-dev.yaml exec frankenphp php -i | grep -i memory_limit
docker compose -f ../../infra/docker-compose-dev.yaml exec frankenphp sh -lc 'php -m | grep -i xdebug || true'
docker compose -f ../../infra/docker-compose-dev.yaml exec frankenphp php artisan test tests/Architecture -vvv
```

## Current Baseline Outcome
- Latest full run: `80 passed, 3 skipped, 0 failed`.
- Duration observed: ~24 seconds.
