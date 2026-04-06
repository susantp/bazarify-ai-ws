# Task Implementation

## Title
Fix queue-worker healthcheck in production compose

## Changes Applied
- Updated `/Users/apache/techbizz/bazzarify-docker/docker-compose.yaml` so the `queue-worker` service explicitly disables the inherited image healthcheck:
  - `healthcheck:`
  - `  disable: true`

## Implementation Notes
- The queue worker runs `php artisan queue:work ...` and does not expose the FrankenPHP image's HTTP metrics endpoint.
- The previous unhealthy state was caused by an inherited probe against `localhost:2019`, not by worker crashes, OOM events, or queue-runtime failure.
- This fix is intentionally narrow and does not change the worker command, queue behavior, or resource limits.
