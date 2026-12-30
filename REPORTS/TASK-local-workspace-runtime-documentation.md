# Local Workspace Runtime Documentation

Date: 2026-12-17

## Follow-up: PostgreSQL volume inventory and backup/restore verification plan (2026-12-30)

The configured Infra root was re-resolved from Brain. Docker volume labels
identify `infra_local_pg` as Compose project `infra`, volume `local_pg`; the
local overlay maps it to `/var/lib/postgresql/data`. Using the official
BusyBox 1.36.1 image (Linux ARM64, no declared image volumes), a no-network
probe ran as UID/GID 70:70 with all capabilities dropped, a read-only
container filesystem, and a read-only `volume-nocopy` mount. It confirmed
`PG_VERSION=13`, and the standard `base`, `global`, and `pg_wal` directories.
The volume root is mode 700 and owned by 70:70. This confirms a PostgreSQL 13
data-directory layout, not cluster consistency or backup integrity. No
PostgreSQL server was started; no records, secrets, or database files beyond
the version marker and top-level directory metadata were read.

No independent backup was verified. The Docker VM disk exists but is excluded
from Time Machine. A prior probe using the PostgreSQL image ran with dropped
capabilities and was permission-inconclusive; it did not establish that the
marker was missing. Three stopped Postgres-image probes and their implicit
anonymous volumes remain, plus one stopped BusyBox metadata probe. They were
not removed. The intended `infra_local_pg` volume was never writable-mounted.

### Proposed backup/restore verification sequence — not performed

1. The owner selects an encrypted, access-restricted destination outside Git
   checkouts and temporary build storage, confirms capacity, retention, and
   who may access the backup. No destination or retention policy is verified.
2. Choose and authorize one capture method. A logical custom-format dump needs
   an authorized compatible PostgreSQL 13 runtime and a consistency window.
   A physical volume copy/snapshot must follow a clean PostgreSQL shutdown and
   confirmation that no writer has the source volume mounted. Do not copy a
   live data directory or start the current service under this task.
3. Record only non-secret backup metadata: source PostgreSQL major version,
   capture time and method, byte size, and a verified checksum. Keep any dump,
   role/global metadata, and credentials out of Brain, repositories, and
   general-purpose temporary directories.
4. For a future restore test, use a distinct disposable volume and isolated
   network with no published ports or application containers. Use PostgreSQL
   13 for a physical restore; for a logical restore, record compatible client
   and server versions. Never attach a test restore to `infra_local_pg`.
5. Validate backup listing, restore exit status, cluster control metadata,
   required extensions and migration state. Any row or business-data checks
   require separate owner approval and should remain aggregate-only. Record
   pass/fail evidence without customer values or secrets.
6. Preserve the original volume and backup throughout verification. Test
   resource cleanup or deletion needs separate authorization; no cleanup,
   volume removal, Compose reset, or service start is part of this plan.

Open decisions: backup destination and retention, capture method, approval to
start a compatible PostgreSQL runtime if a logical backup is chosen, restore
test capacity, aggregate validation criteria, and the owner authorized to
approve later cleanup. No backup, restore, startup, or data copy occurred.

## Problem statement

Document the verified host-local Bazarify runtime so future agents can start
and verify the backend services, web siblings, and iOS Simulator without
guessing Compose files, ports, env files, or data lifecycle. Preserve the
existing generic Compose and native device procedures. Do not change services,
application source, historical reports, or memory.

## Confirmed facts

- Workspace resolver keys `infra`, `backend`, `vendor`, `consumer`, and `mobile`
  resolve to configured checkouts from Brain.
- The local Infra checkout has `.env` and ignored `.env.local.d/compose.yaml`
  plus `.env.local.d/api.yaml`; `env/.infra/.env` is absent in this checkout.
  Both overrides are ignored by Infra's `.env*` rule.
- Active Compose config label orders files as `docker-compose-dev.yaml`,
  `.env.local.d/compose.yaml`, then `.env.local.d/api.yaml`. Config validation
  succeeds with the local root `.env` and this order.
- `API_SRC=../src/backend`, the base `build.context`, and
  `env_file: ../src/backend/.env.local` resolve from the Infra Compose project
  directory to the configured Backend checkout. The Backend `.env.local` and
  `vendor/autoload.php` are present. Database identity settings match Infra's
  configured Postgres name and user; secret values were not printed.
- The local Postgres overlay replaces the custom built image and volume list,
  so it does not mount `POSTGRES_ENTRYPOINT_INITDB` or run the Infra custom
  init SQL. The configured initdb bind path is absent on this checkout.
- The local config uses `postgres:13-alpine`, `redis:7-alpine`, loopback ports
  5432, 6379, 6432, and 8081, named PostgreSQL/Redis volumes `local_pg` and
  `local_cache`, and local Laravel settings including `APP_ENV=local`,
  PgBouncer at `pgbouncer:6432`, Redis at `redis`, and `XDEBUG_MODE=off`.
- FrankenPHP's dev entrypoint starts `php artisan octane:frankenphp`; its
  healthcheck is replaced by the local API overlay to `/up`. It does not run
  Laravel migrations or seeders. FrankenPHP's local queue connection is
  `sync`; the separate worker is explicitly configured for Redis.
- Current read-only health checks returned Laravel `/up` 200, Consumer root
  200, Vendor root 307 (expected unauthenticated redirect), and Metro
  `packager-status:running`. The Docker containers were healthy for PostgreSQL,
  PgBouncer, and FrankenPHP; Redis was running. The web and Metro processes are
  in detached `screen` sessions.
- The host maps the local Larashops API and app hostnames to `127.0.0.1`.
  Bun is available on the host; Consumer's declared script needs explicit Bun
  runtime here for its installed Darwin SWC binding. Vendor's declared dev
  script already invokes Bun for Next.
- All three JavaScript siblings have `bun.lock` files. The known Mobile frozen
  install failure was specific to manifest overrides drifting from its lock;
  `bun install --no-save` was previously verified to work without changing the
  lockfile. Backend uses the Wikimedia Composer merge plugin with
  `Modules/*/composer.json` includes.

## Assumptions

- Another checkout must provision its own root Infra `.env`; secrets are never
  documented or copied. The ignored overlays must be recreated locally from
  the canonical runbook only after confirming the selected infra branch and
  Compose support the required merge tags.
- No migrations, seeds, imports, or database resets are part of app startup.
  A fresh database requires a separately checked backend schema/bootstrap
  procedure.
- Mobile's `--no-save` install fallback is only for the observed override
  drift failure, not a general replacement for the frozen install.

## Root cause analysis

Existing Brain guidance covered the standard `.env` plus `env/.infra/.env`
stack and basic web/mobile startup, but the active local stack instead uses
ignored YAML overlays and a different local env-file set. The actual
container labels and local files establish the correct variant. Consumer's
plain Next script also needs an explicit Bun runtime on this host to load the
installed native SWC package.

## Affected modules

- `RUNBOOKS/local-sibling-runtime.md`: canonical local stack, ignored overlay
  prerequisites/config, backend/JS dependency setup, first-run versus existing
  data, safe lifecycle protections, health checks, Bun runtime and fallback,
  detached servers, and simulator versus physical-device setup.
- `RUNBOOKS/vendor-runtime-verification.md`: pointer to the canonical local
  stack while preserving the standard env-file workflow.
- `CORE/SOURCE_OF_TRUTH.md` and `CORE/ROUTE_MAP_INFRA.md`: distinguish and
  route to the standard and local ignored-overlay Compose configurations.
- No application or Infra files changed. `MEMORY/` and earlier reports remain
  untouched.

## Solution strategy

Keep the existing local-sibling runbook as the single detailed startup
authority. Add copyable, secret-free overlay contents for a fresh local
checkout; document exact file order and only the four selected backend
services. Link Infra and Vendor routing docs to that authority rather than
duplicating setup steps. Preserve generic production/full-stack and Android
flows. Include preflight, persistent volume, stop/restart, detached session,
loopback health, DNS, and app environment guidance.

## Side effects

Only Brain documentation changed. No local runtime, container, volume,
database, app source, historical report, or memory state was changed. No
service was restarted and no dependency was installed.

## Verification steps

- Resolved every targeted sibling from Brain using `scripts/workspace.py`.
- Ran the active local Compose `config --quiet` with its verified file order;
  it passed without starting or recreating services.
- Performed read-only checks: Laravel `/up` returned 200; Consumer root 200;
  Vendor root 307; Metro status returned `packager-status:running`; detached
  Vendor, Consumer, and Mobile screen sessions were listed.
- Inspected Docker labels and non-secret runtime env keys to confirm config
  order, service settings, and local Xdebug mode.
- Confirmed hostname mappings and ignored overlay status without displaying
  secret values.
- Confirmed the two copyable overlay snippets match the active ignored files.
- `bash -n` / `sh -n` passed for runnable runbook shell blocks; Bun's help
  confirms the documented `--no-save` and `--frozen-lockfile` flags exist.
- `git diff --check` passed. No app tests or dependency installs were run
  because this slice changes documentation only.

## Verification gate

The documentation change passed verification. The user has authorized delivery
of the five scoped Brain documentation files to `origin/main`; no memory or
historical report edits are included.
