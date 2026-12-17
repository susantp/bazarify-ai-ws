# Backend Tests Runbook

Set the shell variables used below from the AI checkout as described in [Local checkout paths](../CORE/SOURCE_OF_TRUTH.md#local-checkout-paths). Stop if a lookup fails.

## Canonical command

Run PHP commands through the FrankenPHP service controlled by the infra
repository. Start from the infra root and load both interpolation files; the
infra-specific file alone is incomplete.

```bash
cd "$INFRA"
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan test -vvv
```

Use `docker-compose-dev.yaml` for development/test work and inspect its declared
services before execution. The active services include FrankenPHP, PostgreSQL,
PgBouncer, Redis, storage-link, queue-worker, and static-runner. The canonical
`docker-compose.yaml` is a separate runtime stack; inspect it before choosing
services. Do not substitute PHP-FPM for the configured FrankenPHP runtime.

Examples, all run from the infra root:

```bash
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan test -vvv
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp vendor/bin/pint Modules/.../ChangedFile.php --format agent
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp sh -lc 'vendor/bin/phpstan analyse --memory-limit=512M'
```

The container image does not include Git, so Pint's `--dirty` option cannot
discover changed files. Pass the changed PHP paths explicitly.

## Operational rules

- Backend PHP commands should default to the FrankenPHP container, not host
  PHP.
- If host PHP is unavailable, use the container command above.
- For a focused test run, pass the exact test path to `php artisan test`.
- After backend code changes, reload Octane workers before trusting runtime
  verification:

  ```bash
  docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan octane:reload
  ```

- If the long-lived service shell destabilizes or exits with 137, use a
  one-off container with the same env files and compose file:

  ```bash
  docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test ...'
  ```

## Why this is deterministic

- `phpunit.xml` enforces test-only runtime settings:
  - `memory_limit=1024M`
  - `XDEBUG_MODE=off`
- These settings avoid CLI test memory crashes without changing production
  PHP runtime limits.

## Quick diagnostics

```bash
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php -i | grep -i memory_limit
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp sh -lc 'php -m | grep -i xdebug || true'
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan test tests/Architecture -vvv
```
