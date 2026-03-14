# Task Report

## Title
Backend Octane reload note implementation

## Implementation
- Updated the backend runbook to make `octane:reload` part of the local backend verification workflow after backend code changes.

## Rule
- After backend code changes, reload Octane workers before trusting runtime verification:

```bash
dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```

- If the shorter relative compose path is more appropriate for the current cwd, the equivalent command is:

```bash
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```
