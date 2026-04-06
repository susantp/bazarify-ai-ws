# Active Task

## Title
Backend container command convention

## Status
Completed

## Scope
- persist a brain-level rule for how agents should run commands in the real core backend container
- make the rule explicit that backend means `bazzarify-docker` / `frankenphp`, not the `bazzarify-consumer` proxy repo
- standardize the preferred command form to `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ...`
- keep an absolute compose-path fallback for shells where `BAZZARIFY_DEV_PATH` is not exported

## Reports
- `REPORTS/TASK-backend-container-command-convention.md`
