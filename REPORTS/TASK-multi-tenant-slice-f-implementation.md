# Multi-tenant Slice F — implementation

## Problem statement

Add host-based tenant context after the membership/resource slices: register
primary tenant domains, resolve a tenant from a forwarded customer host,
preserve explicit workspace selection on neutral platform hosts, and route
tenant hosts through the existing vendor app and backend.

## Confirmed facts

- Backend feature worktree: `codex/multi-tenant-slice-f-backend`, based on
  story checkpoint `a473dc427bb97bb3bebd6221b72acbdae2455be5`.
- Vendor feature worktree: `codex/multi-tenant-slice-f-vendor`, based on
  story checkpoint `8ef1b5eed9622fe5b6ff909232a08bd0eb887859`.
- Infra feature worktree: `codex/multi-tenant-slice-f-infra`, based on
  `bazzarify-config` checkpoint `b1c69638fa203d7ec1b676718e8c539740e74e6c`.
- Backend, vendor, and infra changes are uncommitted in their own repositories
  at this report checkpoint. Do not include the infra's pre-existing untracked
  `mysql/` and `nginx/sites/main-site.conf` artifacts.
- Backend and infra use the established `larashops.local` API host for local
  service-to-service requests. The vendor forwards a separate customer-facing
  host so the backend does not need to route API traffic directly on tenant
  vanity hosts.

## Assumptions and root cause analysis

- New tenant provisioning owns the primary tenant host; custom-domain claiming,
  proof-of-control and external DNS automation are outside this slice.
- The first full backend suite exposed 14 failures across existing routes.
  `Dictionary::apiRouteDomain()` read `core.api_route_domain`, but Core merged
  module config during `boot()`, after Laravel route providers had registered
  routes. `route:list --json` showed an empty route domain, dropping the
  `{subdomain}` argument expected by existing controller actions.
- The fix merges Core's existing `config/config.php` inside its existing
  `register()` method, before route providers register routes. This keeps the
  single centralized config authority and restores the configured route
  parameter.

## Affected modules

- Backend Core route-domain config and provider timing; Tenancy tenant-domain
  model, enum, migration, host resolver, context middleware/resolver and
  provisioning; vendor-user response and host-context tests; existing module
  route providers now read the central route-domain method.
- Vendor auth workspace projection, request-host resolution and API header
  forwarding. `TenantWorkspaceSchema.domains` mirrors the backend's active,
  verified host list.
- Infra Compose passes the host/base-domain configuration; the existing Nginx
  frontend accepts tenant wildcard hosts and forwards the original host to the
  existing vendor app.
- Brain invariant, behavior map, host-resolution runbook, plan checkpoint,
  active context and paired Slice F reports.

## Solution strategy

- Add a unique `tenant_domains` registry with canonical host, tenant FK,
  primary flag, pending/active status, verification timestamp and soft deletes.
- Create the primary `{slug}.{TENANT_BASE_DOMAIN}` host atomically with a new
  tenant/membership and mark it active/verified.
- Resolve only exact active, verified domain rows. Reserved platform hosts are
  neutral; unknown or unverified hosts fail closed. Backend membership remains
  mandatory, and conflicting `X-Bazarify-Tenant` / host context is rejected.
- Resolve matching tenant workspace from the authenticated vendor payload and
  forward `X-Bazarify-Tenant-Host`; forward explicit selected tenant only from
  configured neutral hosts.
- Keep the backend API route host on its existing route domain, now centrally
  configurable and available before route registration. Keep tenant frontend
  routing on the existing portal and Nginx proxy.

## Side effects

- Applied the single additive tenant-domains migration to the confirmed local
  `APP_ENV=local` database. No old architecture rows were converted or
  backfilled.
- Reloaded existing Octane/FrankenPHP workers after PHP edits. Local backend
  `/health` returned HTTP 200.
- Built the existing local ARM Nginx image with local ignored
  `nginx/sites/main-site.conf` excluded by the new `nginx/.dockerignore`; that
  local file and infra `mysql/` were left untouched.
- No Consumer or Mobile source changes. Their regression suites were run in
  Slice G.

## Verification steps

- `php artisan route:list --path=api/v1/consumers/product --json` shows
  `{subdomain}.larashops.local` after Core config timing fix.
- Backend full suite: 344 passed, 3 skipped, 1,820 assertions. The final
  focused tenant-host test also passed 4 tests / 12 assertions after adding an
  explicit assertion for `data.payload.user.tenants[0].domains[0]`.
- PHPStan 20/20, Pint on all changed backend PHP paths, and `git diff --check`
  passed.
- Vendor Bun tests: 22 tests / 69 expectations; TypeScript, lint, production
  build, touched-file Prettier and diff checks passed.
- Both Compose configurations validated. The disposable Nginx config test
  passed earlier in this Slice F run; its only output was the existing
  `ssl_stapling` issuer-certificate warning.
- Full outcome table and explicit proof boundaries are in
  `TASK-multi-tenant-slice-f-verification.md`.
