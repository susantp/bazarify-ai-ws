# Infra selective service interface — implementation

## Problem statement

Runtime commands were documented as if the backend checkout were the Compose
control point and as if every environment exposed a `frankenphp` service. The
current infra `release-next` checkout is the orchestration interface and its
Compose file exposes `nginx`, `app`, `mysql`, `test_db`, `pma`, and `mailhog`.
The developer must be able to run a selected subset of services without
starting the complete stack.

## Confirmed facts

- The canonical infra root is `/Users/apache/techbizz/bazzarify/infra`.
- The current tracked Compose file is `docker-compose.yaml`.
- `prepare_context.sh` already centralizes environment validation and uses the
  current Compose file, but its `up`/`build` paths previously ignored service
  arguments and there was no selective `stop` command.
- The backend remains an independent Git root; this change does not move
  application ownership into infra.

## Assumptions

- Compose dependency behavior should remain the default when selected services
  are started.
- Full-stack behavior must remain unchanged when no service names are passed.
- The existing infra untracked operator files are outside this change.

## Root cause analysis

The helper exposed only project-wide operations, while Brain route guidance
described a different Compose filename and service. That made infra look like a
passive file location instead of the selective runtime interface.

## Affected modules

- Infra `headers/docker.h`: pass optional service names to build/up and add
  service-scoped stop.
- Infra `prepare_context.sh`: forward service arguments and skip automatic
  full-stack bootstrap for qualified builds.
- Infra `README.md`: document selective service operations from the infra root.
- Brain `CORE/ROUTE_MAP_INFRA.md` and `CORE/SOURCE_OF_TRUTH.md`: make infra the
  runtime entry point and point at the active Compose file.

## Solution strategy

Keep the existing helper as the interface and make service arguments explicit:
`prepare_context.sh up app mysql`, `build app mysql`, and `stop app mysql`.
No service list retains full-stack behavior. Direct Compose examples use the
same infra root and current service names.

## Side effects

- `build <services>` no longer runs application bootstrap automatically; the
  helper only bootstraps an unqualified full-stack build because a qualified
  build may intentionally omit required dependencies.
- `down` remains project-wide and is unchanged.
- No backend, vendor, consumer, or mobile source code changes are included.

## Verification steps

- `sh -n` passed for `prepare_context.sh` and `headers/docker.h`.
- `git diff --check` passed for both infra and Brain changes.
- `docker compose --env-file .env.example -f docker-compose.yaml config
  --services` passed and resolved `nginx`, `mysql`, `pma`, `test_db`, `app`,
  and `mailhog`.
- The local untracked `.env` omits `APP_SRC`, so the same config check without
  `--env-file .env.example` fails before service resolution; no local env file
  was modified.
- Worktree status remains to be reviewed at the Verification Gate; infra's
  pre-existing untracked operator files are outside this change.
