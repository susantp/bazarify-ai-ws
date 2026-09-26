# Multi-tenant architecture verification — Slice B

## Problem statement

Prove the canonical tenant schema, UUID Teams scope and first-store provisioning
on both the isolated test schema and the actual local PostgreSQL development
runtime before advancing to Slice C.

## Confirmed facts

- `APP_ENV=local`; Laravel's configured driver is PostgreSQL through the
  existing FrankenPHP Compose service.
- The final case-normalized backend worktree passes the full suite and
  PHPStan. The database was rebuilt from canonical migrations and seeded.
- `GET /up` on the existing FrankenPHP service returns HTTP 200 after worker
  reload.
- Seeded super-admin and vendor role pivots use the reserved all-zero platform
  scope. Tenant role pivots remain isolated by their UUID team.

## Assumptions and root cause analysis

- SQLite is used by the automated feature suite; it is not treated as a
  substitute for PostgreSQL migration/seed evidence.
- An initial SQLite-only seed hid PostgreSQL's 10-character phone limit; the
  factory now emits ten-digit values and the real PostgreSQL reset/seed passes.
- Pint `--dirty` cannot run in the existing FrankenPHP image because the image
  contains no Git executable. Pint was run against only changed PHP paths using
  its supported explicit-path mode; no unrelated files were formatted.

## Affected modules

- Backend tenancy migrations/models/provisioning, Spatie permission migration
  and resolver, store creation, seeders/factories, and affected test fixtures.
- AuthManagement permission discovery and seed-directory PSR-4 casing.

## Solution strategy

- Exercise UUID role scoping, ambiguous/inactive membership rejection,
  cross-tenant store assignment rejection, transactional first-store creation,
  idempotent retry and failure rollback.
- Run the canonical fresh migration/seed against local PostgreSQL, then run the
  full application suite, Pint on changed PHP files, PHPStan and a live health
  smoke through the existing FrankenPHP runtime.

## Verification steps and outcomes

- Isolated SQLite `migrate:fresh --seed --force`: passed.
- Local PostgreSQL `migrate:fresh --seed --force`: passed after fixing the
  factory width defect and PSR-4 case mismatch.
- Focused store/permission/tenancy checks: 9 passed, 30 assertions.
- Full backend suite after final changes: 323 passed, 3 skipped, 1,697
  assertions.
- PHPStan (`vendor/bin/phpstan analyse --memory-limit=512M`): passed, 20/20
  targets, no errors.
- Pint: changed PHP files formatted with Pint explicit-path mode. `--dirty`
  specifically is unavailable in the image because `git` is not installed.
- FrankenPHP worker reload: passed. `/up`: HTTP 200.
- Final `git diff --check` and `git diff --cached --check`: passed before the
  feature commit.
- Backend feature commit `cffe44377a687f6188fd4574310db4c8fd453b08` was pushed
  to `origin/codex/multi-tenant-slice-b-schema`; local no-ff merge
  `b6ff49b64f5a1ebd7163eaec63615b284e9a6223` was pushed to
  `origin/multi-tenant/main`. Live `git ls-remote` SHAs match both refs, and the
  feature commit is an ancestor of story. Backend `release-next` was not
  changed.

## Residual scope boundary

Slice B is verified. Tenant request authorization and vendor context transport,
including the atomic reserved-scope-to-tenant role move, are still Slice C and
must be completed before resource-level tenant scoping. No feature is promoted
to `release-next` here.
