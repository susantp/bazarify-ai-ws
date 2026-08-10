# Route Map — Infra

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify-docker`  )
See `CORE/SOURCE_OF_TRUTH.md`. Infra only — never treat this repo as the Laravel backend.

## Load When

Docker compose, FrankenPHP service ops, infra configs, nesting layout questions, runtime reload commands.

## Mandatory Context

- `CORE/SOURCE_OF_TRUTH.md` (backend nesting is co-location only)
- `KNOWLEDGE/INVARIANTS.md` → Persistent-Worker Reload Parity
- `RUNBOOKS/octane-reload.md`
- `RUNBOOKS/backend-tests-runbook.md` when tests run in container
- `MEMORY/DO_NOT_REPEAT.md` (backend≠docker)

## Code / Config Anchors

- Compose: `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`
- Env helper: `$BAZZARIFY_DEV_PATH` → compose directory
- Nested backend working tree (not infra git authority): `/Users/apache/techbizz/bazzarify-docker/src/backend`

## Canonical Runtime Pattern

```bash
docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp <command>
```

Fallback compose path: `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`

## Subroutes

| Subroute | Focus |
|---|---|
| `compose-dev` | docker-compose-dev.yaml |
| `frankenphp-exec` | exec into frankenphp |
| `octane-reload` | Worker reload after PHP edits |
| `nested-backend-layout` | Explain co-location without conflating git roots |
