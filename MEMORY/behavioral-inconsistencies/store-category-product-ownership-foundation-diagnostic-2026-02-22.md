## 1. Title, Date, Scope
**Title:** Store-Category-Product Ownership Foundation Diagnostic (Current State + Migration-Safe Design)  
**Date:** 2026-02-22  
**Scope:**
- Backend/API:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`
- Vendor frontend:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/**`

## 2. Preflight Files Read (names only)
- `invariants.md`
- `behavior-anchors.md`
- `change-log.md`
- `README.md`
- `behavior-map.md`

## 3. Relevant Prior Reports Read (names only)
- `delivery-destination-canonicalization-gap.md`
- `capability-based-access-implementation-2026-02-18.md`
- `store-ownership-current-state-report-2026-02-22.md`
- `store-category-assignment-current-state-diagnostic-2026-02-22.md`

## 4. System Map (modules + key files)
- Product routes/controllers/requests/strategy:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- Category controllers:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewSpecificationsController.php`
- Vendor store routes/controller:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Providers/RouteServiceProvider.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/store.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- Data model (migrations/models):
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2025_11_16_010408_create_stores_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2025_12_28_011748_update_stores_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_03_093850_create_products_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_03_30_223624_create_categories_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_20_071519_create_categorizables_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/database/migrations/2024_07_01_033203_create_permission_tables.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Enums/RoleType.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Models/User.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/Store.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Category.php`
- Vendor UI/actions:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/layout.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/create/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/server/DashboardContainer.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/category.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`

## 5. Current ER Model Summary (text)
### Current schema (text ERD)
- `users (uuid PK)`
  - `hasOne stores` via `stores.user_uuid` (`User::store()` in `User.php:148`)
  - roles/permissions via Spatie tables (`create_permission_tables` migration)
- `stores (uuid PK, user_uuid FK nullable -> users.uuid)`
  - unique: `slug`, `email`, `phone`
  - **not unique:** `user_uuid` (no one-store-per-user DB guarantee)
  - relation: `belongsTo User` (`Store::owner()` in `Store.php:56`)
- `products (uuid PK, user_uuid FK -> users.uuid, sku unique, slug unique, ...)`
  - ownership field is `user_uuid` (`Product::COL_OWNER_UUID`)
  - relation: `belongsTo User` (`Product::user()` in `Product.php:113`)
  - no `store_uuid` column currently
- `categories (uuid PK, legacy id, parent_id tree)`
  - global taxonomy table (no store FK)
  - relations via legacy hierarchy fields (`Category::parent()/children()`)
- `categorizables (category_uuid, categorizable_type, categorizable_uuid)`
  - polymorphic category assignment pivot
  - product assignment currently done through `sync([category])` in product strategy

### Target schema (text ERD; recommended)
- `users (uuid PK)` + role mapping (`vendor`, `super-admin`, etc.)
- `stores (uuid PK, user_uuid FK UNIQUE NOT NULL, ...)`
  - one active store per vendor user (for current scope)
- `categories (uuid PK, parent_id/id tree)` remains global admin-owned taxonomy
- `store_categories (store_uuid FK, category_uuid FK, assigned_by_uuid FK nullable, timestamps)`
  - unique pair (`store_uuid`, `category_uuid`)
- `products (uuid PK, store_uuid FK NOT NULL, leaf_category_uuid FK NOT NULL, user_uuid optional/audit-only transitional)`
  - belongsTo store
  - belongsTo exactly one leaf category (global taxonomy node)

## 6. Current Authorization Matrix (table)
| Endpoint | Route/Auth | Scope rule today | Enforcement location |
|---|---|---|---|
| `GET /api/v1/product-management/products` | `auth:sanctum` | no owner/store scoping | `ProductController::index` (`ProductController.php:54`) |
| `GET /api/v1/product-management/products/{product}` | `auth:sanctum` | no owner/store check | `ProductController::show` (`ProductController.php:100`) |
| `GET /api/v1/product-management/products/{product}/edit` | `auth:sanctum` | no owner/store check | `EditProduct::__invoke` (`EditProduct.php:22`) |
| `POST /api/v1/product-management/products` | `auth:sanctum` | owner set from authenticated user | `ProductController::store` (`ProductController.php:132`) + strategy mapping |
| `PUT/PATCH /api/v1/product-management/products/{product}` | `auth:sanctum` | inline owner-or-super-admin check by `products.user_uuid` | `ProductController::update` (`ProductController.php:175`) |
| `DELETE /api/v1/product-management/products/{product}` | `auth:sanctum` | route exists but controller `destroy` not implemented | `routes/api.php:18` vs `ProductController` class surface |
| `GET /api/v1/product-management/categories` | `auth:sanctum` | global categories | `CategoryController::index` (`CategoryController.php:21`) |
| `GET /api/v1/product-management/categories/{category}/specifications` | `auth:sanctum` | category-bound only, no store scope | `ViewSpecificationsController::__invoke` (`ViewSpecificationsController.php:19`) |
| `PATCH /api/v1/product-management/categories/{category}` | `auth:sanctum` | no role/store restriction beyond auth | `CategoryController::update` (`CategoryController.php:81`) |
| `POST /api/v1/vendor/{user}/stores` | `auth:sanctum` | store owner forced from route user UUID | `StoreController::store` (`StoreController.php:33`) |
| `GET/PATCH/DELETE /api/v1/vendor/{user}/stores/{id}` | `auth:sanctum` | no implemented ownership/business logic | `StoreController::show/update/destroy` placeholders |

## 7. Current Vendor UI/API Assumptions
- Vendor calls backend API directly with bearer token from session middleware (`utils.axios.ts:33`).
- Product create/update payload contains product fields + `category` UUID, not `store_uuid`:
  - create mapping: `useCreateProduct.ts:104-108`
  - update mapping: `useUpdateProduct.ts:288-293`
  - zod schemas expect category UUID only: `config/schemas/product.ts:18`, `:28`
- Category source for product forms is global endpoint `/product-management/categories`:
  - page load: `app/(auth)/products/create/page.tsx:7`
  - action: `actions/category.ts:12-19`
- Store absence check is advisory in dashboard only:
  - `DashboardContainer.tsx:43` shows warning when `!authUser?.store`
  - auth layout does not gate by store presence (`app/(auth)/layout.tsx:14-17`)

## 8. Store↔Category Assignment Truth (what exists / what does not) + evidence
### Exists
- Category-to-product assignment through polymorphic pivot:
  - migration `create_categorizables_table.php:15-21`
  - product writes: `RetailProductStrategy::update` sync (`RetailProductStrategy.php:96-98`)

### Does not exist
- No store-category assignment table (no `store_categories` / `category_store` migration in scope).
- No `Store::categories()` / `Category::stores()` relations.
- No admin assignment endpoint for attaching/syncing categories to store:
  - store routes limited to `apiResource('stores')` in `store.php:9`
  - no assign/sync methods in `StoreController`.
- No server-side check that product category is allowed for actor’s store (store constraint absent throughout product create/update path).

## 9. Gap Analysis vs Target Model
1. Product ownership is user-based (`products.user_uuid`) rather than store-based.
2. Store-category assignment capability is absent in persistence and API.
3. Category fetch for vendor product flow is global, not store-allowed scoped.
4. Vendor-without-store is not blocked from product CRUD server-side.
5. Authorization symmetry is incomplete (`index/show/edit` not scoped while `update` has inline partial check).
6. One-store-per-vendor is not DB-enforced (`stores.user_uuid` missing unique constraint).
7. Product delete route exists but controller behavior is missing (policy symmetry gap).

## 10. Canonical Ownership Rules (target)
1. Categories remain global taxonomy (admin-owned).
2. Vendor product operations require a resolvable vendor store.
3. Product ownership authority is `product.store_uuid`.
4. Product category authority is one leaf category UUID (`leaf_category_uuid`).
5. Vendor may mutate product only if selected leaf category is in `store_categories` for actor’s store.
6. Super-admin/admin may bypass vendor-store restrictions for management operations (policy-defined).
7. Transport data (route params/payload) must be normalized to domain command values before mutation checks.

## 11. Single Authority Enforcement Plan (Policies + query scoping)
- Centralize ownership/visibility rules in Laravel Policies + scoped repository/query methods.
- `ProductPolicy` (single authority):
  - `viewAny`: vendor sees products where `store_uuid == actor.store_uuid`; admin sees all.
  - `view`: same ownership rule.
  - `create`: requires actor store; category in actor store allowlist.
  - `update/delete`: requires product store ownership match; admin bypass.
- `StoreCategoryAssignmentPolicy` (or `StorePolicy` methods):
  - assignment mutations admin/super-admin only.
- Query scoping:
  - apply store scope in index/show/edit paths, not just update.
- Remove inline controller ownership checks in target implementation; controller should call policy/authorize + domain service.

## 12. Data Model Adjustments (phased, migration-safe)
### Phase A (additive, non-breaking)
1. Add `products.store_uuid` nullable FK to `stores.uuid`.
2. Add `products.leaf_category_uuid` nullable FK to `categories.uuid`.
3. Add `store_categories` pivot with FK constraints and unique (`store_uuid`,`category_uuid`).
4. Add unique index on `stores.user_uuid` **after** resolving duplicates.

### Phase B (backfill)
1. Create deterministic default store for vendor users missing store.
2. Backfill `products.store_uuid` by join `products.user_uuid -> stores.user_uuid`.
3. Backfill `products.leaf_category_uuid` from current product-category link (single synchronized category path).
4. Seed `store_categories` for existing stores from currently used product category UUIDs to prevent immediate write breakage.

### Phase C (enforcement)
1. Enable policy checks on all product endpoints.
2. Scope vendor category fetch endpoint to assigned categories.
3. Enforce store existence on vendor product create/update/delete.

### Phase D (tightening)
1. Make `products.store_uuid` and `products.leaf_category_uuid` non-null.
2. Decide on deprecating `products.user_uuid` (retain temporarily for audit/backward compatibility if needed).
3. Remove transitional product-category multi-link write path once leaf FK is canonical.

## 13. API Contract Strategy (vendor + admin)
### Vendor-facing
- Keep client payload untrusted; do not accept `store_uuid` as authoritative input.
- Server derives store from authenticated user context (`auth()->user()->store`).
- Category list endpoint for vendor product forms should return only assigned leaf categories (or scoped tree containing allowed leaves + ancestors for UI).

### Admin-facing
- Add explicit store-category assignment endpoints:
  - set/sync assigned categories for a store
  - optional attach/detach endpoints for incremental ops
- Admin endpoints must validate category UUIDs against global categories table and preserve assignment atomicity.

## 14. Rollout Plan (phases with acceptance criteria)
### Phase 1: Data prep
- **Acceptance:** every vendor user has exactly one store (after deterministic backfill + duplicate resolution report).

### Phase 2: Product ownership backfill
- **Acceptance:** every existing product has resolvable `store_uuid` and `leaf_category_uuid`; unresolved rows output to remediation report.

### Phase 3: Assignment baseline
- **Acceptance:** each store has at least categories used by its existing products in `store_categories`.

### Phase 4: Policy/scoping enablement
- **Acceptance:** vendor cannot read/mutate products outside store scope; category selection for vendor is restricted to assigned set.

### Phase 5: Strict schema
- **Acceptance:** not-null constraints added without data loss; no endpoint relies on user-based ownership checks.

## 15. Runbook (how to run + manual validation checklist)
### Backend/API local runbook (documented commands)
- From backend root:
```bash
cd /Users/apache/techbizz/bazzarify-docker/src/backend
docker compose -f ../../docker-compose-dev.yaml exec frankenphp composer install
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan key:generate
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan optimize:clear
docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test
docker compose -f ../../docker-compose-dev.yaml exec frankenphp composer analyse
```

### Vendor local runbook (documented commands)
- From vendor root:
```bash
cd /Users/apache/techbizz/bazzarify-vendor
bun install
bun run dev
bun run build
bun run lint
```

### Environment expectations (vendor)
- From `/Users/apache/techbizz/bazzarify-vendor/.env.local`:
  - `API_URL` (backend base URL)
  - `APP_KEY` (expected by vendor axios header `X-APP-Key`)

### Minimal manual validation checklist (post-implementation)
1. Vendor with no preexisting store can open product page only after deterministic default store created.
2. Vendor category dropdown includes only store-assigned categories (not full global list).
3. Product create rejects category outside assigned set (403/validation-domain error).
4. Product update rejects reassignment to unassigned category.
5. Admin can assign/sync categories to store and vendor visibility updates accordingly.
6. Index/show/edit/update/delete all obey same policy scope symmetry.

## 16. Drift Checks Performed (what you grepped / traced)
- Traced model/migration ownership fields and constraints:
  - stores, products, categories, categorizables, RBAC tables.
- Traced route registration and auth middleware:
  - ProductManagement and Vendor route providers + routes.
- Traced controller method behavior:
  - product/category/store endpoints and inline ownership checks.
- Traced vendor UI request path:
  - category fetch, product payload mapping, store advisory checks.
- Verified no source-code edits were made outside workspace memory docs.

## 17. No Code Changes Made attestation
Investigation/design only. No application code was changed in:
- `/Users/apache/techbizz/bazzarify-docker/src/backend`
- `/Users/apache/techbizz/bazzarify-vendor`
- `/Users/apache/techbizz/bazzarify-consumer`
- `/Users/apache/techbizz/bazzarify-app`

Only workspace brain documentation under:
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/**`
