# Domain
Vendor Store And Product Ownership

## Summary
Vendor product behavior is store-scoped and backend-owned. The API is the authority for ownership, policy enforcement, category assignment, and SKU allocation rules; vendor UI should enforce UX preconditions but must not become the business authority.

## Architectural Invariant
- Product ownership is derived from authenticated vendor store context on the backend.
- Category assignment validity is enforced against store-assigned categories.
- Initial vendor category entitlement may be bootstrapped from a typed onboarding category set, but runtime authority remains `store_categories`.
- Onboarding category sets are curated by superadmin per store type and apply to future stores by default; existing stores change only through the explicit additive bulk-apply tool.
- Store ownership and category scope are authorization dimensions; SKU identity has separate canonical rules.
- Frontend store guards are UX protections only; backend policy remains the mutation authority.
- Product-authoring readiness requires runtime category assignment, not just store existence.

## Common Failure Modes
- Product visibility or mutation logic fragmented across user-scoped checks instead of store authority.
- Vendor category selection showing global categories when store-assigned categories should be enforced.
- UI allowing navigation into flows that backend policy will later reject.
- No-store product-authoring access bypassing store setup because guard behavior is host-scoped instead of capability-scoped.
- New-store onboarding requiring later manual category sync before product authoring can begin.
- Existing stores missing onboarding defaults being mutated implicitly instead of through explicit admin preview/apply flow.
- Legacy zero-category stores being treated as product-authoring-ready because UI only checks store existence.
- Existing variant hydration/editing depending on formatting-dependent keys rather than stable draft identity.
- Variant SKU generation drifting out of sync between payload generation and backend validation.

## Affected Repositories Or Modules
- `bazzarify-docker/src/backend`
  - `Modules/ProductManagement/**`
  - `Modules/Vendor/**`
- `bazzarify-vendor`
  - `src/modules/product.management/**`
  - `src/modules/vendor/**`
  - `src/app/(auth)/products/**`

## Implementation Anchors
- Backend ownership authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreTypeController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/AdminStoreOnboardingController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Services/StoreOnboardingCategorySetResolver.php`
- Backend persistence and assignment foundation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/Store.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/StoreType.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/StoreOnboardingCategorySet.php`
- Vendor UX boundary:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/category.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-required/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-remediation/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/registration/SetBusinessAndEmailForm.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/variantDraft.ts`

## Source References
- `MEMORY/behavioral-inconsistencies/store-ownership-current-state-report-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-assignment-current-state-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-2-enforcement-implementation-2026-02-23.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-sku-hard-enforcement-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-global-sku-correction-implementation-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/vendor-product-store-guard-and-auth-layout-hydration-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/vendor-store-guard-and-cookie-hydration-implementation-2026-02-22.md`
- `MEMORY/invariants.md`
- `MAP/behavior-map.md`
