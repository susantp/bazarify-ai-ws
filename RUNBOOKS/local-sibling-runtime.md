# Local Sibling Runtime Startup

Created: 2026-09-25

Last verified: 2026-12-17

This runbook is the canonical local startup and endpoint-selection procedure
for the Bazarify web siblings and the native buyer app. It prevents agents from
inventing parallel startup commands or pointing the native app at the wrong
service.

## Runtime ownership

- `bazzarify-vendor` is the vendor web portal and runs on local port `3001`.
- `bazzarify-consumer` is the consumer proxy/BFF and response-schema boundary;
  it runs on local port `3000`.
- `bazzarify-app` is the native buyer UI. Its native runtime uses Metro on
  port `8082` and communicates through the consumer BFF:
  `mobile → consumer → api`.
- The consumer root is not the buyer UI. Buyer product, cart, checkout, and
  order verification belongs to Android/iOS native runtime in `bazzarify-app`.

## Local Docker backend stack

The local stack used for native and web development runs PostgreSQL, PgBouncer,
Redis and Laravel Octane/FrankenPHP in Docker, with the apps and Expo Metro on
the host. Resolve `$INFRA` and `$BACKEND` with `scripts/workspace.py`; do not
derive a sibling path from its directory name.

### Per-checkout prerequisites

This local stack is a machine-local override, not a tracked Infra setup. The
`.env.local.d/compose.yaml` and `.env.local.d/api.yaml` files are ignored by
Infra's `.env*` rule and are not included in a fresh clone. Do not expect them
to arrive from Git or copy another machine's secret files. Provision Infra's
root `.env` locally with the values required by the selected base Compose file
(including database and Redis credentials); keep all values out of Brain.
This local command uses only `--env-file .env`. The generic Compose setup using
`.env` followed by `env/.infra/.env` remains supported when that file and its
matching setup are present.

If the two local overlays are absent, first confirm the Infra checkout has the
development Compose services and supports Compose `!reset` / `!override`
merging, then recreate these local-only files from the reviewed setup below.
Do not start a partial stack when the root `.env` or required overlays are
missing.

The base `docker-compose-dev.yaml` fixes PHP build and env-file paths relative
to the Compose project directory (the Infra root): `build.context: ../src/backend`
and `env_file: ../src/backend/.env.local`. The root `.env` also sets `API_SRC`
to `../src/backend` for the backend bind mount. These paths are resolved from
the first Compose file's project directory, not from the shell's working
directory or the `.env` file. In the standard workspace, all three resolve to
the verified `$BACKEND`, and `$BACKEND/.env.local` must exist before the
one-shot `storage-link` or FrankenPHP can boot. Check the resolved build
context, env-file, and mount before starting the stack. The local API overlay
supplies `APP_ENV=local`, `DB_HOST=pgbouncer`, and port `6432`; `DB_DATABASE`,
`DB_USERNAME`, and `DB_PASSWORD` still come from the Backend `.env.local` and
must match Infra's `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD`.
Verify that relationship without printing values. A nonstandard
`workspace.local.json` path does not rewrite these Compose paths; set `API_SRC`
and override the relevant PHP services' `build.context` and `env_file` in the
ignored local config to point to the same verified `$BACKEND` (use per-machine
absolute paths; replace the inherited `env_file` list with Compose's
`!override` merge tag), then inspect `docker compose config` and stop if they
disagree. Filter only the effective paths when inspecting resolved config;
full config output may contain secret environment values. Do not change the
tracked base Compose file to compensate for a machine-local layout.

`POSTGRES_ENTRYPOINT_INITDB` is also interpreted relative to the Infra Compose
project directory when used as a bind mount. The active local overlay replaces
the PostgreSQL image and its volumes, so it does not use that variable or the
custom init scripts baked into Infra's Postgres image. On this checkout the
configured initdb bind path is absent; that does not block this overlay because
the mount is discarded. Do not report that the custom init SQL ran under this
local stack.

`$INFRA/.env.local.d/compose.yaml`:

```yaml
services:
  postgres:
    image: postgres:13-alpine
    build: !reset null
    ports: !override ["127.0.0.1:5432:5432"]
    volumes: !override
      - local_pg:/var/lib/postgresql/data
      - ./postgres/postgresql.lowmem.conf:/etc/postgresql/postgresql.conf:ro
    command: ["postgres","-c","config_file=/etc/postgresql/postgresql.conf"]
  redis:
    image: redis:7-alpine
    build: !reset null
    ports: !override ["127.0.0.1:6379:6379"]
    volumes: !override
      - local_cache:/data
    command: ["sh","-c","exec redis-server --requirepass \"$$REDIS_PASSWORD\""]
  pgbouncer:
    ports: !override ["127.0.0.1:6432:6432"]
volumes:
  local_pg:
  local_cache:
```

`$INFRA/.env.local.d/api.yaml`:

```yaml
services:
  frankenphp:
    environment:
      APP_ENV: local
      XDEBUG_MODE: "off"
      DB_HOST: pgbouncer
      DB_PORT: "6432"
      REDIS_HOST: redis
      MAIL_MAILER: log
      FILESYSTEM_DISK: local
      QUEUE_CONNECTION: sync
    ports: !override ["127.0.0.1:8081:8081"]
    build:
      args: !reset {}
    healthcheck:
      test: ["CMD-SHELL", "curl -fsS http://127.0.0.1:8081/up || exit 1"]
    depends_on: !override
      pgbouncer:
        condition: service_healthy
      redis:
        condition: service_started
```

The required file order and selected development services are:

The first command validates the merged configuration. Run the following
service start only after completing the fresh-checkout prerequisites below.

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    config --quiet &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    up -d postgres pgbouncer redis frankenphp
)
```

The `up` service list is intentionally limited to backend runtime and its data
services; it does not start queue-worker, static-runner, storage-link, or web
apps. The local API overlay sets FrankenPHP's `QUEUE_CONNECTION=sync`, so
ordinary requests process queued work inline and do not need the separate
queue-worker. The base queue-worker is explicitly configured for Redis; select
it only when verifying work queued through a Redis-backed application
connection. Starting the worker alone does not move the API from `sync` to
Redis. Check the active container's Compose config-file label before running
`up`: the development FrankenPHP mounts the verified Backend checkout at
`/app`, and the production Compose definition shares container names but does
not provide that source mount.

### Fresh checkout order

Before the first Octane start, resolve the sibling roots from Brain, provision
the local env files without printing them, and verify Infra `API_SRC`, Compose
`build.context` / `env_file`, and the FrankenPHP bind all identify the same
`$BACKEND`. Check that `$BACKEND/.env.local` exists. Octane and the
`storage-link` helper execute Artisan, so `$BACKEND/vendor/autoload.php` must
exist first. On a fresh backend checkout without that file, install PHP
dependencies in a one-shot container before starting FrankenPHP:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
BACKEND="$(python3 scripts/workspace.py backend)" &&
(
  cd "$INFRA" &&
  test -f "$BACKEND/.env.local" &&
  {
    test -f "$BACKEND/vendor/autoload.php" ||
      docker compose --env-file .env \
        -f docker-compose-dev.yaml \
        -f .env.local.d/compose.yaml \
        -f .env.local.d/api.yaml \
        run --rm --no-deps --entrypoint composer frankenphp install --no-interaction --prefer-dist
  } &&
  test -f "$BACKEND/vendor/autoload.php"
)
```

This uses the dev image's Composer and mounted backend checkout without
starting Octane. It is only needed when the autoloader is absent. Backend
`README.md` → Getting started documents the normal Composer setup; the
backend's `runbook/vendor-onboarding-bootstrap-deployment.md` documents the
one-shot migration/bootstrap order. Do not use the bootstrap command as a
substitute for verifying existing local data.

For each fresh JavaScript checkout, install from that repository's `bun.lock`
before starting its declared script. Choose only the sibling whose
`node_modules` is absent. Each block resolves from Brain and changes directory
only inside a subshell:

```bash
VENDOR="$(python3 scripts/workspace.py vendor)" &&
(cd "$VENDOR" && test -f bun.lock && bun install --frozen-lockfile)
```

```bash
CONSUMER="$(python3 scripts/workspace.py consumer)" &&
(cd "$CONSUMER" && test -f bun.lock && bun install --frozen-lockfile)
```

```bash
MOBILE="$(python3 scripts/workspace.py mobile)" &&
(cd "$MOBILE" && test -f bun.lock && bun install --frozen-lockfile)
```

`--frozen-lockfile` keeps the checked-in lockfile authoritative. Ensure Bun is
on `PATH` first, as described below; do not switch to npm or Node tooling.
Provision each app's ignored local env separately: Vendor and Consumer need
their local `.env.local`, and Mobile needs its local `.env`. Confirm app API
origins without printing any keys or credential values.

Known Mobile-only fallback: a previous frozen install failed because the
Mobile manifest's overrides had drifted from `bun.lock`; `bun install
--no-save` completed without changing that lockfile. Use this only when the
Mobile frozen install reports that specific overrides/lock drift, not for
other failures or for Vendor/Consumer. It can update local `node_modules` but
must preserve `bun.lock`; compare its checksum before and after:

```bash
MOBILE="$(python3 scripts/workspace.py mobile)" &&
(
  cd "$MOBILE" &&
  before="$(shasum -a 256 bun.lock)" &&
  bun install --no-save &&
  test "$before" = "$(shasum -a 256 bun.lock)"
)
```

The Backend also uses `wikimedia/composer-merge-plugin` to merge
`Modules/*/composer.json` into Composer's dependency graph. A previous local
install showed lock metadata drift. After `vendor/autoload.php` is available,
check both the root lock metadata and the merged module graph before Octane.
Composer `validate` checks whether the root lock matches `composer.json`; the
merge plugin reads its included module manifests at runtime. See the
[Composer CLI reference](https://getcomposer.org/doc/03-cli.md#validate) and
[merge-plugin usage](https://github.com/wikimedia/composer-merge-plugin#usage).

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps --entrypoint composer frankenphp validate --strict &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps --entrypoint composer frankenphp install --dry-run --no-interaction --prefer-dist
)
```

If Composer reports that the lock is stale or merged module requirements do
not match it, stop and reconcile the Backend module manifests and lock through
the Backend dependency workflow. Do not run `composer update` as a startup
repair; the merge-plugin workflow uses update to incorporate changed module
manifests into the root lock, and it can change locked package versions.

#### First database initialization versus existing data

This Compose startup does not run Laravel migrations, seeders, or imports.
First confirm whether the selected `local_pg` volume is empty or already
contains local data; never infer that from a missing checkout or a newly
created container. PostgreSQL init scripts only run for a new empty data
directory. The active local overlay uses the stock PostgreSQL image and the
configured `POSTGRES_DB`, `POSTGRES_USER`, and password to initialize its
default database and role on an empty `local_pg` volume; it does not create a
sample database or run the custom Infra init SQL. For a deliberately new local
database, start PostgreSQL first and wait for `pg_isready`, then start
PgBouncer and Redis and wait for PostgreSQL/PgBouncer health and Redis to be
running:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    up -d postgres pgbouncer redis
)
```

With Composer dependencies ready, apply migrations and run the one-shot
onboarding check against the new database before exposing the API. These
commands follow Backend `runbook/vendor-onboarding-bootstrap-deployment.md`
using this local Compose file order:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps --entrypoint php frankenphp artisan migrate --force &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps --entrypoint php frankenphp artisan vendor:ensure-onboarding-bootstrap
)
```

The bootstrap command may seed missing onboarding records; inspect the
database first and do not run it casually against an existing workspace. The
local API overlay replaces the base startup dependency list, so run the
one-shot `storage-link` service before FrankenPHP if the checkout needs the
public storage symlink:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps storage-link &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    up -d frankenphp
)
```

For an existing volume, preserve its contents, verify PostgreSQL/PgBouncer
health, and inspect migration status and required application data before any
migration or bootstrap command. Do not reinitialize, reseed, bulk import, or
clear volumes as part of ordinary app startup. If a startup command reports a
missing schema or data, stop and follow the relevant backend procedure rather
than retrying with destructive initialization. Once the dependencies are up
and `vendor/autoload.php` exists, `artisan migrate:status` is a read-only
preflight; it does not authorize migrations or seeders:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    run --rm --no-deps --entrypoint php frankenphp artisan migrate:status
)
```

### Existing data and lifecycle

Before starting anything, inspect listeners on `5432`, `6379`, `6432`, and
`8081`, and inspect the selected Compose project with `docker compose ps` and
the running container's `com.docker.compose.project.config_files` label. If a
port is occupied or the label differs, identify the owner and stop; do not
switch Compose files or silently choose another port. Validate the merged
configuration with `config --quiet` before `up`.

This overlay stores PostgreSQL and Redis data in named `local_pg` and
`local_cache` volumes. Normal `stop`, `restart`, and `up -d` preserve those
volumes. Never use `down -v`, volume removal, prune, or a different Compose
definition to clear or replace local data. Stop only named services when
needed:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    stop frankenphp pgbouncer redis postgres
)
```

If the data services are still running and only FrankenPHP needs a restart:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    restart frankenphp
)
```

The FrankenPHP entrypoint starts `php artisan octane:frankenphp`; it does not
run Laravel migrations or seeders. Schema migration and any required bootstrap
are separate backend operations; check current backend instructions and live
database state before running them. PostgreSQL init scripts are a separate
first-volume initialization path; do not assume they rerun against an existing
volume. Inspect current schema and data before any initialization or seeding.
The API overlay keeps `XDEBUG_MODE=off`; Xdebug may still be installed in PHP,
but it remains inactive for this local API runtime.

### Health checks

Use the same Compose file order and service selection for status checks:

```bash
INFRA="$(python3 scripts/workspace.py infra)" &&
(
  cd "$INFRA" &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    ps postgres pgbouncer redis frankenphp &&
  docker compose --env-file .env \
    -f docker-compose-dev.yaml \
    -f .env.local.d/compose.yaml \
    -f .env.local.d/api.yaml \
    exec -T postgres pg_isready &&
  curl -fsS -o /dev/null -w 'Laravel /up HTTP %{http_code}\n' http://127.0.0.1:8081/up
)
```

Postgres and PgBouncer must be healthy and Laravel `/up` must return HTTP 200.
Redis has no healthcheck in this local overlay; confirm it is running and let
the API's health/readiness or an application request establish Redis use.

## Canonical web startup

Always inspect the target sibling's `package.json` before starting it and use
its declared script. Port overrides are passed through the script; do not
replace the script with a hand-written `next dev`, `bunx next dev`, or another
custom server command.

From the resolved Vendor checkout:

```bash
VENDOR="$(python3 scripts/workspace.py vendor)" &&
(cd "$VENDOR" && bun run dev -- --port 3001 --hostname 127.0.0.1)
```

From the resolved Consumer checkout:

```bash
# This explicit Bun runtime avoids the host's Next SWC native loader mismatch.
CONSUMER="$(python3 scripts/workspace.py consumer)" &&
(cd "$CONSUMER" && bun --bun run dev -- --port 3000 --hostname 127.0.0.1)
```

On the verified macOS host, the Consumer script's plain `next dev` child was
loaded by Node and failed to load the installed Darwin SWC binding. The
`bun --bun run dev` form keeps script execution and the Next child on Bun; it
was verified with the current Consumer checkout. Vendor's declared dev script
already invokes `bun --bun next dev`, so keep its standard `bun run dev`
command. For a physical device that must reach Consumer over Wi-Fi, bind the
Consumer dev server to a host-reachable interface (for example, pass
`--hostname 0.0.0.0`) and use the host's reachable LAN address. A simulator can
use the loopback-only binding.

Verify the listeners before browser or native checks:

```bash
curl -I http://localhost:3001 &&
curl -I http://localhost:3000
```

The vendor root may return a login redirect. The consumer root may return its
under-construction proxy landing page. Those responses still confirm that the
correct processes are bound; API and authenticated route checks must target
their actual paths.

For named local Browser routes, the host mapping must point
`local-ne.larashops.local`, `vendor.larashops.local`, and
`consumer.larashops.local` to `127.0.0.1`. Check `/etc/hosts`; if a mapping is
missing, ask the user to add the approved local mapping rather than editing the
host file. Vendor's normal local backend API origin is
`http://local-ne.larashops.local:8081/api/v1`; confirm each app's ignored local
environment files (`API_URL` for Vendor/Consumer) without printing their
values. Keep app keys, session secrets, Redis passwords, and other credentials
out of reports and logs.

## Bun-only JavaScript and TypeScript tooling

Use each sibling's declared Bun scripts (`bun run <script>`), `bunx` for
package executables, and Bun's built-in test API from `bun:test`. Do not replace
these with `node`, `node:test`, `node:assert`, `npm`, or `npx`; Node-compatible
imports inside the application do not authorize switching the project's
tooling or test runner. Keep Bun test files outside Next.js production
typechecking when its compiler cannot resolve Bun's test-only module.

Ensure Bun is on `PATH` in interactive shells and detached sessions:

```bash
export PATH="$HOME/.bun/bin:$PATH"
bun --version
```

Check the requested port before starting a second process. The examples below
use detached `screen` sessions so the servers survive a terminal/chat turn;
resolve each root from Brain and launch only if no healthy listener already
belongs to that app. These commands intentionally bind both web apps to host
loopback; use the LAN binding guidance above for physical-device traffic.

```bash
screen -ls
```

Consumer, from its verified root:

```bash
CONSUMER="$(python3 scripts/workspace.py consumer)" &&
(cd "$CONSUMER" && screen -dmS bazarify-consumer bun --bun run dev -- --port 3000 --hostname 127.0.0.1)
```

Vendor, from its verified root:

```bash
VENDOR="$(python3 scripts/workspace.py vendor)" &&
(cd "$VENDOR" && screen -dmS bazarify-vendor bun run dev -- --port 3001 --hostname 127.0.0.1)
```

Attach with `screen -r bazarify-consumer` (or the Vendor session) and detach
with `Ctrl-A`, then `D`. To stop one, first confirm its session and listener
belong to that sibling, then use `screen -S <session> -X quit`. Verify the
resulting listener is gone. Do not kill by port number alone.

## Native app endpoint selection

The ignored local `.env` may contain secrets; never commit it or copy secret
values into Brain documentation. Native development resolves the Consumer
origin from the LAN host Expo advertises in `Constants.expoConfig.hostUri`. It
uses the plain IPv4 host on iOS and `<IPv4>.nip.io` on Android, both on Consumer
port `3000`. Metro remains on port `8082`; its port is not reused for API
requests. `Platform.OS` selects the host format, so do not edit `.env` when
switching between Android and iOS.

For local native checks:

1. Start the consumer BFF on `3000` before launching the app.
2. Use the declared mobile scripts from
   `$MOBILE/package.json`:

   ```bash
   MOBILE="$(python3 scripts/workspace.py mobile)" &&
   (cd "$MOBILE" && bun run start)
   ```

   ```bash
   MOBILE="$(python3 scripts/workspace.py mobile)" &&
   (cd "$MOBILE" && bun run android)
   ```

   ```bash
   MOBILE="$(python3 scripts/workspace.py mobile)" &&
   (cd "$MOBILE" && bun run ios)
   ```

3. Verify buyer behavior in an Android or iOS native runtime. Do not use the
   consumer web root or Expo web as a substitute for buyer verification.

`EXPO_PUBLIC_DEV_API_ORIGIN` may override automatic discovery for remote BFFs,
VPN-specific routing, tunnel/localhost Metro sessions, or IPv6 API hosts. Set
it to the reachable Consumer origin only; do not include credentials, an API
path, query, or fragment. The override is used as-is on both platforms and
does not receive a `.nip.io` suffix. Native development fails with
`DEV_API_ENDPOINT_UNRESOLVED` when Expo advertises no supported private IPv4
LAN host and no override is set, or `DEV_API_ENDPOINT_INVALID` when the
override is malformed. It does not fall back to stale per-platform `.env`
URLs. Non-development builds and web continue to use the configured
`EXPO_PUBLIC_ROOT_URL`, `EXPO_PUBLIC_AUTH_URL`, and `EXPO_PUBLIC_CONSUMER_URL`
values and their existing app defaults.

### iOS Simulator loopback setup

For a host-local iOS Simulator session, the Consumer can bind to
`127.0.0.1:3000`, and Expo can use localhost Metro on `8082`. Launch the
declared Mobile script from `$MOBILE` with IPv4-first DNS and an explicit
loopback Consumer origin:

```bash
MOBILE="$(python3 scripts/workspace.py mobile)" &&
(
  cd "$MOBILE" &&
  screen -dmS bazarify-mobile env \
    NODE_OPTIONS=--dns-result-order=ipv4first \
    EXPO_PUBLIC_DEV_API_ORIGIN=http://127.0.0.1:3000 \
    bun run ios --go --localhost
)
```

The `ios` script owns Metro port `8082`; do not start another Metro if
`http://127.0.0.1:8082/status` returns `packager-status:running`. Check the
single sanitized `DEV_API_ENDPOINT_RESOLVED` log for
`source=explicit-override` and `origin=http://127.0.0.1:3000`, then verify the
Consumer on `3000`. iOS Simulator's `127.0.0.1` reaches the host. On a
physical iPhone or Android device, loopback points to the device itself: use a
LAN-reachable Consumer origin and LAN Metro session, with the host firewall
and server bind allowing device access. Android's normal `.nip.io` resolution
and ADB reverse fallback are documented below. Do not reuse the simulator
override on a physical device.

After the laptop joins a different network, restart Metro with `bun run start`
so Expo advertises the new LAN host, then reload the installed app. Existing
module-level API clients use the resolved origin at app startup; live network
roaming is not detected until restart/reload. Check the single sanitized
`DEV_API_ENDPOINT_RESOLVED` log for platform, source and origin when confirming
which development endpoint was selected.

## Reuse the running native runtime

Before starting Metro, request `http://localhost:8082/status`. If it reports
`packager-status:running`, identify and reuse the existing mobile Metro
process. Do not launch another `bun run start`, move to another port, or kill
the process without first identifying its owner. For JavaScript or styling
changes, use the existing Metro terminal and press `r` to reload the app; a
native rebuild is not needed.

On this host's macOS 27 setup, use Device Hub to select and open the existing
iOS device/app. The Expo `bun run ios` / `bun run start` then `i` flow opens the
Device Hub handoff. If the device shows Expo's development-server list, select
the Bazarify server; if iOS asks whether to open Bazarify, accept that prompt.
Do not search for or launch the old standalone Simulator app when Device Hub
already shows the device. The current iOS build helper still prints that old
fallback when it finds no booted device; open/select the device in Device Hub
first, then use the repository helper.

When macOS reports `loginwindow` as frontmost, Device Hub desktop input
cannot take focus even if the host event permission check passes. Stop
retrying desktop activation. Use `simctl` for iOS inspection and the Android
procedure below for interactive native proof when either platform satisfies
the acceptance criteria. For an iOS-specific interaction or an OS prompt
that requires the user, request the specific action once.

### Android native verification while macOS is locked

Use the existing Android QA emulator and Metro even when macOS is locked.
Run ADB from the host using its absolute SDK path. Request host escalation if
the managed shell cannot reach the ADB server. The current SDK is at
`~/Library/Android/sdk`.

```sh
android_sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
"$android_sdk/emulator/emulator" -list-avds
"$android_sdk/platform-tools/adb" devices -l
```

Reuse the listed QA device if it is online. If none is running, start the
existing QA AVD with no desktop window and keep that process running.
The current host verified this with
`Pixel_3a_API_34_extension_level_7_arm64-v8a`.

```sh
"$android_sdk/emulator/emulator" -avd <listed-qa-avd> -no-window -no-audio -no-snapshot-save
```

Select its serial from `adb devices -l` and wait until
`adb -s <serial> shell getprop sys.boot_completed` returns `1`. Attach the
installed Bazarify development client to the running Metro on port 8082
with its current LAN address. For this project, supplying a loopback URL
through `adb reverse` can make automatic API resolution fail with
`DEV_API_ENDPOINT_UNRESOLVED`. Verify the sanitized
`DEV_API_ENDPOINT_RESOLVED` log and that the local Consumer endpoint
answers before running checkout.

```sh
"$android_sdk/platform-tools/adb" -s <serial> shell am start -a android.intent.action.VIEW \
  -d 'bazzarify://expo-development-client/?url=http%3A%2F%2F<host-LAN-IP>%3A8082' \
  -p com.techbizz.bazzarify
```

Use `adb shell uiautomator dump` or `adb exec-out screencap -p` to inspect
the app and `adb shell input` for interaction. Confirm the screen after each
action. This path completed native COD checkout and database reconciliation
while macOS was locked on 2026-11-26. On 2026-11-30 host ADB also captured the
Android screen and opened Account. The app's logged Consumer origin matched
the host LAN address and the Consumer service answered HTTP 200.

#### ADB reverse fallback for Android Consumer traffic

When the AVD cannot reach the current host LAN/nip.io Consumer origin but host
ADB can reach the running services, keep Metro's development-client connection
on the host LAN URL and forward only the Consumer port through ADB. Start the
declared Mobile script with the local Consumer origin override; the override's
loopback URL reaches the host only because of the matching ADB reverse rule.
Do not assume `127.0.0.1` reaches the host without that rule. This fallback
was verified on 2026-12-01 with the existing AVD, Metro on 8082 and Consumer on
3000 while the Mac desktop was unavailable.

```sh
"$android_sdk/platform-tools/adb" -s "$android_serial" reverse tcp:3000 tcp:3000 &&
MOBILE="$(python3 scripts/workspace.py mobile)" &&
(cd "$MOBILE" && EXPO_PUBLIC_DEV_API_ORIGIN=http://127.0.0.1:3000 bun run start)
```

Attach the existing development client to Metro using the current host LAN
address on port 8082. Confirm Metro logs
`DEV_API_ENDPOINT_RESOLVED` with `platform=android`,
`source=explicit-override` and the intended Consumer origin. Then verify an
app-owned screen fetch and the host Consumer response. `adb reverse --list`
confirms the emulator mapping. Prefer the ordinary automatic LAN discovery
when it works; remove the reverse rule after the verification session when it
is no longer needed.

A working ADB capture and input path establishes host access. A logged-out
screen, HTTP rejection, or failed user lookup belongs to app/API triage.
Request a Mac unlock only for a specific desktop action that failed and has
no approved fallback. Report the operation and observed failure.

#### Local synthetic buyer session

For Slice F, the reusable seeded QA buyer is
`slice-f-qa-20261130@iana.org`, UUID
`01a22c1e-47a7-7169-81a1-1628e313a1ad`. On 2026-12-01 its normal Android
login and authenticated Account lookup succeeded, and its order list included
`ORD-20261130-171628-7115a85a`. On 2026-12-05 the same owner completed one
fresh native COD checkout, producing `ORD-20261205-235314-f0e86bc9`; Android
Details/Tracking and authenticated Consumer tracking matched its persisted
promise and totals. These orders are proof fixtures; do not submit checkout
again to reproduce accepted evidence.

1. Open **Account** in the Android app. Reuse a signed-in local synthetic
   buyer if available. Otherwise use **Account → Login** with the recorded
   seeded QA buyer. Confirm the local backend/database target and exact buyer
   UUID before any fixture or credential operation.
2. If the existing seeded account's password is unusable, reset only that
   synthetic buyer in the local development database using Laravel Tinker.
   Generate a fresh disposable password at runtime and pass it to the Tinker
   process over stdin; do not put it in command arguments or environment
   variables, echo it, or retain it in files, shell history, logs, screenshots
   or Brain. Do not run this against a shared or non-local environment. Preserve
   the buyer UUID, address and orders. Then sign in through the normal Android
   **Account → Login** screen; do not bypass authentication or treat a database
   row/token creation alone as native sign-in proof.
3. Confirm Account shows the intended buyer and the authenticated
   `/api/v1/auth/user` lookup resolves to that same buyer. Keep credentials and
   tokens out of diagnostics. Do not enroll another buyer just because a
   password needs a local reset.
4. Before any separately authorized checkout, inspect the buyer's order list
   and persisted orders for an existing proof result. Reuse an accepted proof;
   submit only when the current task explicitly authorizes a new durable order,
   and never retry an ambiguous submission.
5. For an auth failure, capture the sanitized route, HTTP status and error
   classification. Trace the app request through Consumer's
   `/api/v1/consumers/auth/login/credentials` or
   `/api/v1/consumers/auth/register/credentials` to the matching backend route.
   After credential success, check Consumer's `/api/v1/auth/user` lookup.
   Identify the failing operation before retrying or requesting user action.

#### iOS Device Hub fallback

Device Hub accessibility enumeration can fail even while the Mac is unlocked
and the simulator works. If Computer Use returns `-10005 timeoutReached` for
Device Hub, check one ordinary Mac app to distinguish a Device Hub-specific
failure, then stop retrying that accessibility call. From the host, use
`xcrun simctl list devices booted` to identify the existing device and
`xcrun simctl io <UDID> screenshot <temporary-path>` to inspect its actual
screen. The repository's `bun run start` followed by `i` still opens the iOS
client; the accessibility failure is not evidence that Expo launch failed.
Use `simctl` for its supported app lifecycle, URL, and privacy operations.
`simctl io` has no tap command. The user authorized host interaction as the
fallback for this Device Hub failure. The tested host path below supports
actual input even when Device Hub's Computer Use enumeration fails. Follow
the active tool policy when selecting a host fallback; authorization does not
remove confirmation requirements for sensitive UI actions.

1. From the host, inspect the current Device Hub window with
   `CGWindowListCopyWindowInfo([.optionOnScreenOnly,.excludeDesktopElements],
   kCGNullWindowID)` and select its owner `Device Hub`. Capture that window with
   `screencapture -x -o -l <window-number> <temporary-path>`; `-o` excludes shadow.
2. Read the image's original dimensions with `sips -g pixelWidth -g pixelHeight`.
   Convert an observed image target into desktop points using the current
   window bounds: `screenX = bounds.X + imageX * bounds.Width / imageWidth`,
   and the equivalent Y formula. Use original image pixels, not a resized chat
   preview. Do not reuse the example coordinates below after window movement.
3. Check host input permission, activate Device Hub, verify foreground focus,
   and deliver the event **in the same host process**. A separate activation
   command can lose focus before the click; a click may then hit Codex instead.
   This guarded command was tested for Home → Cart and Cart → Home:

```sh
# Replace 884 331 with coordinates from the current window capture.
swift - 884 331 <<'SWIFT'
import AppKit
import CoreGraphics
let args = Array(CommandLine.arguments.suffix(2))
guard args.count == 2, let x = Double(args[0]), let y = Double(args[1]) else {
    fatalError("Supply observed screen x y")
}
guard CGPreflightPostEventAccess() else { fatalError("Host input permission missing") }
guard let app = NSRunningApplication.runningApplications(withBundleIdentifier: "com.apple.dt.Devices").first else {
    fatalError("Device Hub not running")
}
guard app.activate(options: [.activateAllWindows]) else { fatalError("Activation failed") }
Thread.sleep(forTimeInterval: 1)
guard NSWorkspace.shared.frontmostApplication?.bundleIdentifier == app.bundleIdentifier else {
    fatalError("Device Hub did not take focus")
}
let point = CGPoint(x: x, y: y)
let source = CGEventSource(stateID: .hidSystemState)
for kind in [CGEventType.mouseMoved, .leftMouseDown, .leftMouseUp] {
    CGEvent(mouseEventSource: source, mouseType: kind, mouseCursorPosition: point, mouseButton: .left)?.post(tap: .cghidEventTap)
    Thread.sleep(forTimeInterval: 0.1)
}
Thread.sleep(forTimeInterval: 1)
print("Delivered input at", point)
SWIFT
```

4. Capture a fresh native `simctl` screenshot and inspect the resulting screen.
   Event delivery or a passing permission probe alone is not proof of a tap.
   If input permission is false, request the specific macOS Accessibility grant
   once; do not bypass macOS consent. On 2026-09-30 the host permission was true
   and actual forward/back navigation passed despite continuing AX timeouts.

Do not restart Metro or rebuild the app to repair Device Hub accessibility.
The working fallback solves the verification interaction blocker; it does not
claim that Device Hub's AX enumeration bug is repaired. Evidence:
`REPORTS/TASK-tenant-store-commerce-operations-verification.md` → Slice F iOS
host access and Device Hub recovery.

## Native rebuild boundary

- JavaScript, style, and design-system component edits use the installed
  development client plus the existing Metro reload.
- Expo SDK, native dependency, config-plugin, or generated native project
  changes can make the installed development client stale. Rebuild and
  reinstall using the existing helpers from the mobile repository root:
  `bash scripts/ios-build-steps-dev.sh` or
  `bash scripts/android-build-steps-dev.sh`. These are build helpers, not
  `package.json` scripts; `bun run ios` and `bun run android` only launch Expo
  for an existing native client. The iOS clean prebuild runs CocoaPods as part
  of its helper. Confirm the native module is present in `app.config.ts` before
  rebuilding. A `Cannot find native module` message after a native dependency
  change is a stale-client/build signal to check, not a reason to rewrite
  screen code first.
- Android's verified build failed under host JDK 27 and passed with JDK 17
  scoped to that build. Keep the selection scoped; do not change global Java
  configuration.
- The native helper comments use Bun for Metro commands and Device Hub for the
  iOS no-device recovery. `bun run ios` and `bun run android` still launch Expo
  for an existing native client; the helper scripts build native binaries.

## Mobile tooling baseline

The current package scripts are Bun-owned. Use `bun run lint`, not a guessed
standalone ESLint invocation. Historical SDK 54 lint reports show an ESLint
9/AJV `missingRefs` / `defaultMeta` crash before source linting; that is not the
current baseline. The latest full check on the SDK 57 stack had zero lint
errors (14 warnings) and Expo Doctor passed 18/18. If the old crash returns,
capture the current package versions and full `bun run lint` output and
diagnose that installed toolchain before carrying forward a baseline waiver.

## Recovery

- If a requested port is occupied, inspect the owning process and repository
  before stopping it. Do not silently move the service to another port.
- If native screens show a proxy 404 or the wrong HTML app, first verify that
  port `3000` is the consumer BFF rather than the vendor server.
- If native API calls fail, inspect `hostUri` and
  `DEV_API_ENDPOINT_RESOLVED`, check the resolved raw-IP/`.nip.io` address from
  the device, and confirm Consumer is reachable on `3000`. For tunnel,
  localhost, VPN-specific, or IPv6 routing, set
  `EXPO_PUBLIC_DEV_API_ORIGIN`; do not restore manual platform URL blocks.
- For the macOS 27 native visual flow, follow “Reuse the running native
  runtime” above before starting or rebuilding anything.
- If the package script itself changed, treat the current `package.json` as the
  authority and update this runbook in the same Brain change.

## Related authority

- Sibling identity and roots: `CORE/SOURCE_OF_TRUTH.md`
- Vendor-authenticated browser checks: `RUNBOOKS/vendor-runtime-verification.md`
- Native ownership boundary: `CORE/ROUTE_MAP_MOBILE.md`
- Consumer proxy boundary: `CORE/ROUTE_MAP_CONSUMER.md`

## Infra production origin TLS handoff (2026-12-17)

At this handoff, Infra `bazzarify-config` is the active/latest line; no
`release-next` promotion was performed. The tracked Cloudflare Origin CA
certificate has public SHA-256 fingerprint
`20:78:D3:0C:F6:5C:E9:18:48:C3:C5:37:D6:31:9E:C4:6C:24:4D:8A:CB:09:02:1B:E6:9F:3C:C3:95:5B:47:10`.
A matching private key is tracked in Git and must be treated as exposed.
Production use is **unknown**. Existing evidence covers local TLS tests only;
no approved, documented read-only production-origin access procedure or
production deployment record was found. The Cloudflare edge certificate is
not evidence of which certificate the origin serves.

For a future read-only verification, first resolve Infra from Brain and verify
its configured status. Use only an already documented, owner-approved method
that identifies the production origin. Compare the certificate observed by
that method (SHA-256 fingerprint, serial, and SAN) with the tracked certificate
and an existing production deployment or Cloudflare origin-certificate
inventory. If the documented method is absent, ambiguous, or shows only the
Cloudflare edge, stop and report production status as unknown; do not discover
an origin, bypass Cloudflare, or use the tracked key. Any certificate rotation
or repository/history remediation requires separate authorization.

The user canceled all work on historical `pgdata.tar.gz` from `f7f183a`.
Do not inspect, restore, query, or clean up that archive unless separately
authorized.
