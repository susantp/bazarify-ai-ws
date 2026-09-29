# Tenant Host Resolution

Status: Slice F implementation. Product/API ownership remains in backend; the
vendor portal selects presentation context and infra routes requests.

## Request flow

1. Tenant provisioning creates a primary host as `{tenant-slug}.{TENANT_BASE_DOMAIN}` and records it in `tenant_domains` as active and verified.
2. `vendor.*` and `admin.*` are application-role hosts: the former serves the Vendor app and the latter serves the Admin app. Neither identifies a tenant. Both are configured neutral hosts, so they allow an explicitly selected, membership-authorized tenant context. A registered tenant host selects its exact tenant for presentation and locks workspace switching to that tenant.
3. Vendor API requests carry the original customer-facing host in `X-Bazarify-Tenant-Host`. `X-Bazarify-Tenant` is sent only from configured neutral app/platform hosts when a user explicitly selected a workspace.
4. Backend `TenantHostResolver` normalizes the forwarded host, treats configured neutral/reserved hosts as platform context, and otherwise requires an exact active, verified `tenant_domains.host` match. `TenantContextResolver` still requires active membership and rejects a conflicting selected tenant.
5. The backend API continues to receive requests at its configured API route domain; the forwarded tenant host is context data, not a route host or permission grant.

## Host configuration

- Local default: `TENANT_BASE_DOMAIN=bazzarify.local`.
- Role-specific application hosts such as `vendor.larashops.local` and `admin.larashops.local` must remain in neutral-host configuration. Do not register them as tenant domains or infer tenant identity from their subdomain label.
- Production `TENANT_BASE_DOMAIN` must match the DNS wildcard and certificate used by the environment. The certificate inspected during Slice F covers `*.bazzarify.com` and `bazzarify.com`.
- Infra's existing Nginx frontend wildcard sends requests to the existing vendor app and forwards `X-Forwarded-Host`. Do not create a second vendor app or infer tenant context from an untrusted `X-Forwarded-Host` directly in backend business logic.
- Existing API route groups use `core.api_route_domain`. Core merges its config during provider registration, before route providers resolve the domain template. When changing this, verify `php artisan route:list --json` still shows `{subdomain}.larashops.local` (or the configured template), not an empty domain.
- No external DNS record management, domain-claim UI, or custom-domain verification flow is implemented. The current enrollment path creates the primary tenant subdomain during first-tenant provisioning.

## Verification

Run backend checks from the infra Compose root with both environment files and the active dev Compose file. The host-context feature suite covers registered, unknown, pending, reserved, and mismatched hosts and the vendor-user `domains[]` payload. Verify the live backend after PHP edits by reloading FrankenPHP/Octane workers and checking `/health`.

For JavaScript/TypeScript sibling tooling, follow `CORE/DIRECTIVES.md` and M-27; this runbook does not define a second tooling rule.

See `REPORTS/TASK-multi-tenant-slice-f-implementation.md` and `REPORTS/TASK-multi-tenant-slice-f-verification.md` for this slice's commands, checks, boundaries, and repo checkpoints.
