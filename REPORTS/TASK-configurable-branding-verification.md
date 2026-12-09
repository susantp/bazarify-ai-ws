# Configurable Branding — Backend Slice A Verification

Date: 2026-12-09
Scope: Backend platform projection and tenant name/accent API only

## Problem statement

Verify that Slice A exposes stable platform branding defaults and tenant-effective workspace identity without weakening tenant context, authorization, API-envelope, caching, or shared marketplace boundaries.

## Confirmed facts

- Backend `release-next` at implementation start was `4b05c223dcd00cfb649550d2c22dd0f74bacf36b`; fetched local, tracking, and live refs agreed.
- The live platform route requires the existing wildcard local API host. A request using `127.0.0.1` did not match that route; the correct `consumer.larashops.local` request returned the expected response.
- Tenant URL, logo upload, Vendor settings UI, and all client adoption are explicitly outside Slice A.

## Assumptions

- Tests use the repository's PHPUnit configuration and in-memory SQLite for isolation. PostgreSQL migration behavior was checked separately against the running local PostgreSQL service.
- Deployment configuration values are validated/fallback inputs, not tenant-editable records.

## Root cause analysis

There was no existing branding endpoint or tenant branding consumer in the application siblings. Verification therefore covers the new Backend producer, tenant authorization boundary, migration, and actual public HTTP response; client schema parity is deferred until a client consumes the additive contract.

## Affected modules

The 14 Backend Slice A files are listed in the paired implementation report. No application sibling other than Backend was modified.

## Solution strategy

Use existing tenant resolution and role checks, dedicated platform config, an additive tenant settings table, normalized color pairs, field-keyed request validation, and no-store response headers. Preserve platform/shared-marketplace branding for buyer surfaces and do not expose storage keys.

## Side effects

- Applied `2026_12_09_000000_create_tenant_brand_settings_table` to local PostgreSQL; status reports `[4] Ran`. PostgreSQL inspection confirmed primary UUID, unique `tenant_uuid`, and FK to `tenants.uuid` with `ON DELETE CASCADE`.
- The accepted Verification Gate permitted cleanup and delivery. A temporary public response capture was removed; no fixture, order, or application data was cleaned up.
- No `release-next` ref was changed.

## Verification steps and results

- Full Tenancy and Consumer feature suites: **96 passed, 725 assertions**.
- Final focused tenant/platform branding feature suites: **8 passed, 78 assertions**, including active-member read, tenant-admin write, vendor/operator/platform-only write denials, nonmember/suspended/host mismatch cases, inheritance and clear-to-inherit behavior, invalid pair/contrast errors, unsupported `support_url` field-keyed error, safe config fallback, and same-worker sequential tenant isolation.
- Explicit PHPStan over all 12 changed production PHP paths: **no errors**. The paths were provided because the default configuration omits `Modules`.
- Containerized Pint: **14 changed PHP files passed**. PHP syntax checks passed for the changed source/test files; `git diff --check` passed.
- Route listing confirmed the public platform route has only `api` middleware. Tenant routes use `api`, JSON enforcement, Sanctum authentication, and `ResolveTenantContext`.
- Tenant read/write behavior was exercised through Laravel HTTP feature requests with authenticated tenant roles; live socket HTTP verification was performed for the public platform endpoint.
- FrankenPHP workers were reloaded and healthy afterward. Live `GET /api/v1/consumers/branding` on `consumer.larashops.local` returned HTTP 200 with the shared envelope, defaults (`Bazarify`, `#F05625` / `#11181C` for both modes), nullable platform contact/assets, and `Cache-Control: max-age=0, no-store, private`.
- Search across Vendor, Consumer, and Mobile found no existing branding caller/parser requiring a synchronized schema change. Residue scan found no TODO/FIXME, placeholder, or stub in the touched application paths.
- Post-merge focused branding tests passed again: **8 tests, 78 assertions**.

## Verification boundary

Tenant support URLs are not writable in A. Submitting `support_url` receives a field-keyed 422 as an unsupported field; invalid deployment-config URLs safely fall back to `null`. Logo keys are reserved but no tenant asset write or client presentation is claimed. No Browser or native-client branding verification is applicable to this Backend-only slice.

## Git delivery evidence

- Feature `codex/configurable-branding-slice-a-backend`: `f9f6c9c943034ea955207b6f6a04b01b352f779e`.
- Story `branding/main`: `160fd11b0d795cc499b5695d2c08167184f25789`, with parents `4b05c223dcd00cfb649550d2c22dd0f74bacf36b` and `f9f6c9c943034ea955207b6f6a04b01b352f779e`.
- Feature and story local, tracking, and live origin refs match. Story worktree is clean and the feature commit is an ancestor of the story.
- Backend `release-next` remains locally, in tracking, and live at `4b05c223dcd00cfb649550d2c22dd0f74bacf36b`.
- The active plan was corrected to record the actual feature branch name and distinguish field-keyed rejection of unsupported tenant URL/asset writes from safe fallback of invalid deployment-config URLs.
