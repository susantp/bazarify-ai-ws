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

## Slice B — Vendor workspace settings, assets and portal chrome

Date: 2026-12-09. Implemented on dedicated feature branches from the verified story bases: Backend `codex/configurable-branding-slice-b-backend` at base `160fd11b0d795cc499b5695d2c08167184f25789`; Vendor `codex/configurable-branding-slice-b-vendor` at base `8b1a1c2afd297b68b27951af5c46c41b61f5d3eb`. The approved feature commits were pushed and locally merged into each `branding/main`; no release promotion occurred.

Backend adds tenant-authorized raster asset replace/clear, ownership-scoped storage and URL projection, upload validation, and branding disk defaults that handle absent/blank overrides safely. Vendor adds the tenant-admin workspace branding editor and action/schema boundary, platform identity in existing portal entry points, workspace chrome branding, and system-driven light/dark appearance. The light/dark identity fallback and accent use one scoped CSS media-query mechanism; no separate global theme provider or toggle was introduced. Existing tenant resolution, role authority, dashboard descriptors, store identity, and shared marketplace scope remain unchanged.

Application changes are confined to Backend Tenancy/Core branding and filesystem configuration, and Vendor workspace branding, portal shell/guest entry points, and `src/app/globals.css`. Exact paths are available in each feature branch's `git status`; the paired verification report records the path inventory and checks. No Consumer, Mobile, or Infra application code was changed.

Backend paths: `.env.example`; `config/filesystems.php`; `Modules/Core/app/Enums/BrandAssetScope.php`; `Modules/Core/app/Services/BrandAssetStorage.php`; `Modules/Tenancy/app/Http/Controllers/TenantBrandController.php`; `Modules/Tenancy/app/Http/Requests/TenantBrandAssetRequest.php`; `Modules/Tenancy/app/Models/TenantBrandSettings.php`; `Modules/Tenancy/app/Services/TenantBrand.php`; `Modules/Tenancy/app/Services/TenantBrandAsset.php`; `Modules/Tenancy/routes/api.php`; `Modules/Tenancy/tests/Feature/TenantBrandTest.php`.

Vendor paths: `src/app/(auth)/layout.tsx`; `src/app/(auth)/store-created/page.tsx`; `src/app/(auth)/store-required/page.tsx`; `src/app/(auth)/workspace/branding/page.tsx`; `src/app/(auth)/workspace/members/page.tsx`; `src/app/(auth)/workspace/page.tsx`; `src/app/(guest)/(guestAdmin)/register/page.tsx`; `src/app/(guest)/layout.tsx`; `src/app/(guest)/login/page.tsx`; `src/app/globals.css`; `src/modules/auth/components/client/BrandingEditor.tsx`; `src/modules/auth/components/server/TenantMembersManager.tsx`; `src/modules/auth/components/server/WorkspaceSelection.tsx`; `src/modules/auth/domain/branding-actions.ts`; `src/modules/auth/domain/schemas/BrandingSchema.ts`; `src/modules/core/components/server/AppSidebar.tsx`; `src/modules/core/components/server/BrandIdentity.tsx`; `src/modules/guest/components/client/VendorRegistrationForm.tsx`; `src/modules/guest/components/client/registration/Banner.tsx`; `src/modules/guest/components/client/registration/Header.tsx`; `src/modules/guest/components/client/registration/RegistrationRequest.tsx`; `src/modules/guest/components/client/registration/WhySellOnBazzarify.tsx`.

The canonical development runtime was restored from Infra's `docker-compose-dev.yaml` after a failed restart attempt with production `docker-compose.yaml`. The production Compose attempt logged `Could not open input file: artisan`; the development service then started healthy with the normal Backend checkout mounted at `/app` and `/up` returned 200. The temporary Slice B FrankenPHP containers were removed after confirming their Infra project/service/oneoff labels. Shared database/cache services and the Infra repository's local untracked files were left intact.

Delivery: Backend feature `159d7b24fc47dbe8120ebe7e09617c5ca8f882d5` was pushed, then locally merged with `--no-ff` to `branding/main` at `8fec356b251e58b97d18849227091cd8a1f3fcc1` (parents `160fd11b0d795cc499b5695d2c08167184f25789`, `159d7b24fc47dbe8120ebe7e09617c5ca8f882d5`). Vendor feature `6376aac38e1d80d8063d3f0e98edf712090e6f76` was pushed, then locally merged with `--no-ff` to `branding/main` at `f095d874066f2bcb77b0bb72e926966a758df110` (parents `8b1a1c2afd297b68b27951af5c46c41b61f5d3eb`, `6376aac38e1d80d8063d3f0e98edf712090e6f76`). Feature/story local, tracking and live refs match. Backend `release-next` remains `4b05c223dcd00cfb649550d2c22dd0f74bacf36b`; Vendor `release-next` remains `8b1a1c2afd297b68b27951af5c46c41b61f5d3eb`. Vendor's separate dirty `codex/vendor-format-baseline` worktree was preserved.

Slice C remains the next planned slice. It is not included in this implementation checkpoint.
