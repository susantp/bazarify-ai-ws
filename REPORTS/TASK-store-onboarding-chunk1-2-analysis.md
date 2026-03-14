# Task Report

## Title
Store onboarding rollout chunks 1 and 2 analysis

## Problem Statement
The current vendor onboarding path still creates a store without store type or onboarding category assignment. Category entitlement only appears later through an admin-only `store_categories` sync, which leaves new stores unable to author products until a separate manual admin action occurs. Chunks 1 and 2 are intended to replace that gap with a typed onboarding foundation and synchronous category assignment during store creation.

## Confirmed Facts
- Vendor store creation currently accepts only `name`, `email`, and `phone` in `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/config/schemas/set.business.email.form.ts` and `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Requests/Store/StoreCreateRequest.php`.
- Vendor store setup currently posts directly to `vendor/{userUuid}/stores` via `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`.
- Backend store creation in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php` creates the store and returns it, but does not attach any onboarding category set.
- Store-category authority currently exists only through `store_categories` plus the admin sync endpoint in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/store.php` and `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`.
- Vendor product category fetch is already store-scoped in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`.
- The current store-required page still tells vendors that categories are assigned later by super-admin in `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/store-required/page.tsx`.
- Repository inspection found no existing `store_type` or onboarding-category-set domain foundation in current vendor/backend code.

## Root Cause Analysis
- The current model treats store creation and category entitlement as separate concerns, but the user experience requires them to behave as one onboarding capability.
- There is no explicit domain to represent onboarding defaults by store type, so store creation cannot snapshot initial category entitlement.
- Vendor UI has no way to communicate what categories a store will receive because that information does not yet exist as an accessible configuration.

## Affected Modules
- Backend vendor module
- Backend product/category ownership integration
- Vendor store setup form and store-required flow
- Brain memory and behavior mapping for onboarding/category ownership

## Architectural Direction
- Add a backend-owned store-type and onboarding-category-set foundation.
- Keep onboarding defaults in DB-backed authoritative models, not code flags on categories.
- Snapshot category assignments at store creation time synchronously so a newly created store leaves creation in a usable state.
- Preserve existing `store_categories` as the runtime authority for product authoring.

## Assumptions
- One active onboarding default category set per store type is sufficient for the initial rollout.
- The initial store types can be seeded generically and managed in DB without requiring a large taxonomy design in this slice.
- Chunk 3 post-creation success UX will consume data introduced here, but is not required to finish Chunks 1 and 2.

## Side Effects To Verify
- Store creation validation and uniqueness rules still behave correctly after adding store type.
- Vendor users without stores can still complete the prerequisite flow with return intent.
- Newly created stores receive category rows in `store_categories` immediately.
- Product authoring sees the assigned categories without waiting for a later admin sync.
