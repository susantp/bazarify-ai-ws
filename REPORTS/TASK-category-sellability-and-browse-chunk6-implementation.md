# Chunk 6 Implementation

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 6: store-category authority alignment

## What Changed
- Backend store-category grant paths now enforce sellable categories instead of the old leaf-only assumption:
  - onboarding set updates reject non-sellable categories
  - direct per-store sync rejects non-sellable categories
  - store creation resolves only sellable onboarding categories
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/AdminStoreOnboardingController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Services/StoreOnboardingCategorySetResolver.php`
- Backend category infrastructure now exposes sellable filtering cleanly:
  - category index accepts `filter[sellable]`
  - store onboarding seed data now defaults from sellable categories instead of leaves
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Category.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/seeders/StoreOnboardingCategorySetSeeder.php`
- Store readiness now reflects product-authoring reality rather than raw category rows:
  - store model gained a `sellableCategories()` relation
  - vendor auth payload and admin user store summaries now count sellable assigned categories only
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/Store.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/Vendor/ShowVendorUserController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/AdminUserIndexController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/AdminUserShowController.php`
- Vendor admin onboarding UI now reflects the aligned authority model:
  - picker source changed from leaf categories to sellable categories
  - copy now teaches sellable-category semantics instead of leaf semantics
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/settings/store-onboarding/page.tsx`
- While testing the direct sync path, a real route/controller mismatch was uncovered and fixed:
  - `vendor/{user}/stores/{store}/categories` endpoints were still using pre-prefix controller signatures
  - category read/sync actions now match the mounted route parameter order

## Intent
- Keep store grants, vendor authoring authorization, onboarding defaults, and readiness guards on the same sellable-node model.
- Stop old leaf-only store-category assumptions from surviving behind the newer product/category domain rules.
