# Configurable Branding — Backend Slice A Implementation

Date: 2026-12-09
Mode: APPLY, Slice A only

## Problem statement

Add a backend-owned platform display-brand projection and tenant-scoped workspace display-name and light/dark accent overrides, while keeping marketplace scope, tenant authorization, platform deployment configuration, and native build identity separate.

## Confirmed facts

- Tenant selection and host verification remain owned by `ResolveTenantContext`, `TenantAccess`, and the existing tenant host checks.
- Active tenant members can read effective workspace branding. Only a tenant administrator in the resolved workspace can read raw settings or replace text/color overrides.
- Platform display defaults are deployment configuration, not database state. Logo keys are reserved in the tenant table but are not writable or emitted by the tenant editor contract in this slice.
- The platform endpoint is additive. Searches across Vendor, Consumer, and Mobile found no existing branding response parser or caller to update.

## Assumptions

- Defaults remain `Bazarify` and the current light/dark accent pair `#F05625` with foreground `#11181C`.
- Tenant support URLs and image uploads are not part of Slice A. Unsupported tenant fields are rejected with field-keyed errors.

## Root cause analysis

The platform had no typed display-brand projection or tenant-owned workspace display overrides. Reusing platform configuration for tenant state would violate scope and deployment ownership; the implementation therefore adds a separate tenant settings row and resolves it only through the active authorized tenant context.

## Affected modules

- `config/branding.php`
- `Modules/Core/app/Support/BrandColor.php`
- `Modules/Core/app/Services/PlatformBrand.php`
- `Modules/Consumer/app/Http/Controllers/PlatformBrandController.php` and `Modules/Consumer/routes/api.php`
- `Modules/Tenancy/app/Models/Tenant.php`, `TenantBrandSettings.php`, `TenantBrand.php`, `TenantBrandUpdateRequest.php`, `TenantBrandController.php`, the settings migration, and `Modules/Tenancy/routes/api.php`
- Platform and tenant branding feature tests under `Modules/Consumer/tests/Feature/Http/Controllers/` and `Modules/Tenancy/tests/Feature/`

## Solution strategy

- Added dedicated platform display config and a validated projection with safe defaults, URL/email handling, origin-constrained logo URLs, normalized six-digit colors, and WCAG AA text-contrast checks.
- Added one tenant settings row per tenant with nullable display name, reserved light/dark logo keys, paired light/dark accent values, timestamps, soft-delete timestamp, and cascading tenant foreign key.
- Added effective read, admin-only raw settings read, and full replacement update routes under the existing tenant resolver and authentication middleware. The write request accepts only display name and light/dark color pairs; unknown keys are field-keyed validation failures.
- Added an additive public platform branding route outside the guest-only product routes so an authenticated caller receives the same public projection.

## Side effects

- The tenant-brand migration was applied to the local PostgreSQL development database for verification. Its unique tenant index and cascading FK were inspected. No rollback or data cleanup was performed.
- The public platform response is `no-store`; workspace reads and writes are `private, no-store`.
- No Vendor, Consumer, or Mobile code was changed.

## Verification steps

See [TASK-configurable-branding-verification.md](TASK-configurable-branding-verification.md) for the exact regression, static-analysis, migration, runtime, and Git evidence.

## Delivery

- Feature commit/push: `f9f6c9c943034ea955207b6f6a04b01b352f779e` on `codex/configurable-branding-slice-a-backend`.
- Actual local feature-to-story no-ff merge and story push: `160fd11b0d795cc499b5695d2c08167184f25789` on `branding/main`.
- `release-next` remains at `4b05c223dcd00cfb649550d2c22dd0f74bacf36b`; no release promotion occurred.
