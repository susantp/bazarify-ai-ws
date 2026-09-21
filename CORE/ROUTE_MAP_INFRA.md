# Route Map — Infra

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify/infra`  )
See `CORE/SOURCE_OF_TRUTH.md`. Infra only — never treat this repo as the Laravel backend.

## Load When

Docker Compose service operations, infra configs, nesting layout questions, and runtime reload commands.

## Mandatory Context

- `CORE/SOURCE_OF_TRUTH.md` (backend and infra are independent Git roots)
- `KNOWLEDGE/INVARIANTS.md` → Persistent-Worker Reload Parity
- `RUNBOOKS/octane-reload.md`
- `RUNBOOKS/backend-tests-runbook.md` when tests run in container
- `MEMORY/DO_NOT_REPEAT.md` (backend≠docker)

## Code / Config Anchors

- Compose: `/Users/apache/techbizz/bazzarify/infra/docker-compose.yaml`
- Infra helper: `/Users/apache/techbizz/bazzarify/infra/prepare_context.sh`
- Infra project env: `/Users/apache/techbizz/bazzarify/infra/env/.infra/.env`
- Backend working tree (separate Git root): `/Users/apache/techbizz/bazzarify/src/backend`

## Canonical Runtime Pattern

```bash
cd /Users/apache/techbizz/bazzarify/infra
docker compose --env-file env/.infra/.env -f docker-compose.yaml <command> [service...]
```

The current Compose services are `nginx`, `app`, `mysql`, `test_db`, `pma`, and
`mailhog`. Name only the services needed for the task; omitting the service
list preserves full-stack Compose behavior. Compose starts declared
dependencies unless `--no-deps` is passed.

Examples:

```bash
docker compose --env-file env/.infra/.env -f docker-compose.yaml up -d app mysql
docker compose --env-file env/.infra/.env -f docker-compose.yaml exec app <command>
docker compose --env-file env/.infra/.env -f docker-compose.yaml stop app mysql
```

The helper exposes the same selective interface:

```bash
./prepare_context.sh up app mysql
./prepare_context.sh build app mysql
./prepare_context.sh stop app mysql
```

## Subroutes

| Subroute | Focus |
|---|---|
| `compose` | docker-compose.yaml |
| `app-exec` | exec into the selected application service |
| `octane-reload` | Worker reload after PHP edits |
| `workspace-layout` | Explain co-location without conflating git roots |
