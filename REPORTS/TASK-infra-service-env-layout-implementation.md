# Infra service env layout — implementation

## Problem statement

The selective infra command reached Compose, but the current untracked infra
`.env` supplied `API_SRC` while `docker-compose.yaml` interpolated `APP_SRC`.
Compose therefore warned that `APP_SRC` was unset and failed with an empty
volume source. Environment ownership must follow the service boundary without
centralizing application-sibling secrets.

## Confirmed facts

- Infra is the runtime control point and currently uses `docker-compose.yaml`.
- The Compose file has `nginx`, `app`, `mysql`, `test_db`, `pma`, and `mailhog`.
- Application siblings retain their own `.env` files.
- Infra's Compose interpolation values and service container values can be
  separated: the former belong to `env/.infra/.env`; the latter belong in
  service-specific `env_file` directories.

## Assumptions

- The service env layout is `infra/env/.<service>/{.env,.env.example,.env.local?}`.
- Secret `.env` and `.env.local` files remain ignored and are never committed.
- Compose continues to receive the infra project env explicitly through the
  helper and documented direct commands.

## Root cause analysis

The helper loaded the legacy root `.env` implicitly, while the current Compose
file expected a different variable name. Service variables were also embedded
in Compose rather than being owned by the corresponding service env file.

## Affected modules

- Infra `env/.infra`, `env/.app`, `env/.mysql`, `env/.test_db`, and `env/.pma`.
- Infra `docker-compose.yaml`, helper headers, `.gitignore`, and README.
- Brain infra route and active context documentation.

## Solution strategy

Use `env/.infra/.env` for Compose interpolation (`APP_SRC`, project identity,
UID/GID, and init paths). Use service `env_file` entries for app, MySQL,
test database, and phpMyAdmin container variables. Make the helper invoke
Compose with the infra env file explicitly. Preserve sibling repository envs
where they already live.

## Side effects

- Direct Compose commands must include `--env-file env/.infra/.env`.
- The legacy root infra `.env` is not deleted in this slice; it remains an
  operator-owned compatibility file until migration cleanup is separately
  approved.
- Existing application sibling env files are untouched.

## Verification steps

- Reproduce the old warning with `./prepare_context.sh up app mysql` before the
  fix (captured in the task conversation).
- Run shell syntax and diff checks.
- Run `docker compose --env-file env/.infra/.env -f docker-compose.yaml config`.
- Run the selective helper path and confirm no `APP_SRC` warning or empty
  volume error.
- Run the full `./prepare_context.sh up` path. Env loading passed without the
  warning, but the app image build failed on multiple Debian Bullseye security
  package `404 Not Found` responses from `php-fpm/Dockerfile`; no containers
  remained running.
