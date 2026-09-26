# Multi-tenant Slice F — verification

## Problem statement

Verify tenant-host resolution and proxy routing without weakening membership,
platform-role, buyer, or existing route behavior.

## Confirmed facts

- Core route config is available before route-provider registration; the
  registered route keeps its `{subdomain}` parameter.
- A tenant host maps only to an exact active, verified `tenant_domains` row.
  Backend membership validation remains required after host mapping.
- The vendor-user API emits active, verified tenant hosts as `domains: string[]`,
  and the vendor Zod schema requires that exact field.
- The local backend environment was `APP_ENV=local`. The new migration was
  pending before the work and is now recorded as batch 2.

## Assumptions and root cause analysis

- Backend full-suite route errors were caused by Core config registration
  timing, confirmed by `route:list --json` showing `"domain":""` before the
  fix and `{subdomain}.larashops.local` afterward.
- Existing local data is not a production database. Only the additive domain
  registry migration was applied; no legacy data backfill occurred.
- The Browser login-page smoke verifies the existing vendor app responds on a
  tenant-like host, not an authenticated tenant role or data surface.

## Affected modules

- Backend Core, Tenancy, AuthManagement vendor-user payload, and route
  providers.
- Vendor auth/session host selection and tenant-host forwarding.
- Infra Compose environment, Nginx host routing and build context exclusion.
- Consumer and Mobile were unchanged and were regression-tested because buyer
  APIs must remain cross-tenant.

## Solution strategy

Use backend-owned domain records and membership checks as authority; let the
vendor select a presentation workspace from its authenticated payload and
forward the original host; route frontend requests through the existing Nginx
and vendor app. Keep the backend API hostname and customer-facing host as
separate values.

## Side effects

- `tenant_domains` now exists in the local PostgreSQL development database.
- FrankenPHP workers were reloaded and returned healthy.
- An empty verification-created `infra_frontend` network was removed. Existing
  infra-local `mysql/` and `nginx/sites/main-site.conf` were not edited, staged,
  or deleted.

## Verification steps and outcomes

| Check | Outcome |
|---|---|
| Backend route table | Passed: `api/v1/consumers/product` shows `{subdomain}.larashops.local` |
| Previously failing backend route suites | Passed: 15 tests / 81 assertions across six files |
| Full backend suite | Passed: 344 tests, 3 skipped, 1,820 assertions |
| Final tenant-host feature suite | Passed: 4 tests / 12 assertions, including registered/unknown/pending/reserved/conflicting hosts and the vendor-user `domains[]` response leaf |
| PHPStan | Passed: 20/20 configured targets, no errors |
| Pint | Passed on explicitly listed changed PHP files through FrankenPHP |
| Local migration | Passed: `create_tenant_domains_table` applied in batch 2 |
| Worker reload / live health | Passed: `octane:reload`; `/health` returned `{"status":"ok","version":"1.0.0"}` |
| Vendor Bun tests | Passed: 22 tests / 69 expectations; `bun:test` used; no `node:test` or `node:assert` matches in JS/TS source/test trees |
| Vendor TypeScript / lint / build | Passed; lint exit code 0 |
| Vendor touched-file Prettier | Passed |
| Consumer Bun tests | Passed: 9 tests / 16 expectations |
| Consumer TypeScript / lint / build | Passed; lint exit code 0 with 29 warnings |
| Mobile test suite via Bun script | Passed: 128 suites / 178 tests |
| Mobile TypeScript / lint | Passed; lint exit code 0 with 14 warnings |
| Compose production and development config | Passed using both declared environment files |
| Nginx disposable config check | Passed earlier in Slice F; existing issuer-certificate `ssl_stapling` warnings remain |
| Browser | Existing vendor login page rendered at `tenant-a.localhost:3001/login`; no credentials were submitted |
| Residue | No Node test/assert imports, TODO/FIXME, placeholder path or new dead symbol found in touched code; temporary verification network removed |

## Residual scope boundary

- No authenticated Browser test used a tenant-admin account, and no successful
  tenant-workspace page was visually verified. Backend feature tests prove the
  host-to-membership contract; the available Browser check only proves the
  existing portal login page responds on a tenant-like host.
- External wildcard DNS was not created or queried. Infra routing and the
  inspected certificate cover `*.bazzarify.com`; the local default is
  `bazzarify.local`. Each deployed `TENANT_BASE_DOMAIN` must match its actual
  DNS/certificate. No custom-domain enrollment/verification UI exists.
- Nginx was syntax-tested in a disposable container, not started as part of the
  running ecosystem. The live backend, Consumer, vendor dev server, and mobile
  regression checks were not disturbed or duplicated.
- Consumer lint reports 29 warnings and Mobile lint reports 14 warnings, all
  with zero errors; these are current repository warnings, not Slice F
  failures.
- At the original Slice F checkpoint, Slice G was still active. Slice G and
  its backend/vendor story deliveries have since completed; see
  `REPORTS/TASK-multi-tenant-slice-g-verification.md`. Story-to-`release-next`
  promotion remains a separate approval boundary.
