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
- `RUNBOOKS/tenant-host-resolution.md` when changing frontend host routing
- `MEMORY/DO_NOT_REPEAT.md` (backend≠docker)

## Code / Config Anchors

- Compose: `/Users/apache/techbizz/bazzarify/infra/docker-compose.yaml`
- Compose interpolation files: `/Users/apache/techbizz/bazzarify/infra/.env` and `/Users/apache/techbizz/bazzarify/infra/env/.infra/.env`
- Backend working tree (separate Git root): `/Users/apache/techbizz/bazzarify/src/backend`

## Production / full-stack runtime pattern

```bash
cd /Users/apache/techbizz/bazzarify/infra
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose.yaml <command> [service...]
```

The production/full-stack Compose services are `postgres`, `pgbouncer`, `redis`,
`queue-worker`, `frankenphp`, `vendor`, `consumer`, and `nginx`. The development
Compose file additionally declares `storage-link` and `static-runner` and
omits the application frontends. The infra env file is not sufficient alone;
load both files in the order shown. Name only the services needed for the task;
omitting the service list preserves full-stack Compose behavior. Compose starts
declared dependencies unless `--no-deps` is passed.

Use `docker-compose-dev.yaml` for local backend development and tests when the
Backend source checkout must be mounted at `/app`. This is a separate runtime
definition with different service details; inspect its declared services and
mounts before selecting it. In particular, do not replace a healthy development
FrankenPHP container with the production image when a local source mount is
required. See `RUNBOOKS/backend-tests-runbook.md` and `MEMORY/DO_NOT_REPEAT.md`
M-26.

Examples:

```bash
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose.yaml up -d frankenphp postgres
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose.yaml exec frankenphp <command>
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose.yaml stop frankenphp postgres
```

## Subroutes

| Subroute | Focus |
|---|---|
| `compose` | docker-compose.yaml |
| `app-exec` | exec into the selected application service |
| `octane-reload` | Worker reload after PHP edits |
| `workspace-layout` | Explain co-location without conflating git roots |
