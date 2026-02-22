## Date
2026-02-22

## Scope
- Backend/API:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`
- Vendor frontend:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/**`

## Preflight Files Read (Names Only)
- `invariants.md`
- `behavior-anchors.md`
- `change-log.md`
- `README.md`
- `behavior-map.md`

## Relevant Prior Reports Read
- `store-ownership-current-state-report-2026-02-22.md`
- `store-category-assignment-current-state-diagnostic-2026-02-22.md`

## A) Data Model Reality (Backend)
### Stores
- Migration `2025_11_16_010408_create_stores_table.php`:
  - `stores.uuid` primary key.
  - `stores.user_uuid` FK to `users.uuid`, nullable.
  - `stores.slug` unique.
  - initially `stores.name` unique.
- Migration `2025_12_28_011748_update_stores_table.php`:
  - drops unique on `name`.
  - adds unique on `email` and `phone`.
- Confirmed: no unique index on `stores.user_uuid`, so one-store-per-vendor is not DB-enforced.

### Products
- Migration `2025_04_03_093850_create_products_table.php`:
  - `products.user_uuid` FK to `users.uuid`.
  - no `store_uuid`.
  - inline TODO comment references future `user_uuid -> store_uuid` deprecation path.
- Model `Product`:
  - owner field constant is `COL_OWNER_UUID = user_uuid`.
  - relationship is `user(): belongsTo(User)`.
  - no store relation.

### Categories
- Migration `2025_03_30_223624_create_categories_table.php`:
  - global table keyed by `uuid`.
  - hierarchy uses legacy `id` and `parent_id`.
  - no `store_uuid`.
- Model `Category`:
  - tree behavior via `parent()/children()` on `parent_id`/`id`.
  - no store relationship.

### Category-product linkage
- Migration `2025_04_20_071519_create_categorizables_table.php`:
  - polymorphic pivot (`category_uuid`, `categorizable_type`, `categorizable_uuid`) with composite primary key.
- Product-category writes:
  - `RetailProductStrategy::create()` and `::update()` use `categories()->sync([category_uuid])`.
- Practical effect today:
  - schema allows polymorphic many-to-many.
  - create/update behavior currently enforces one active category assignment per product write path.

## Current Schema ERD (Text)
- `users (uuid PK)`
  - hasOne `stores` by `stores.user_uuid`
  - hasRoles via `model_has_roles`
- `stores (uuid PK, user_uuid FK nullable, slug unique, email unique, phone unique)`
  - belongsTo `users`
  - no relation to categories/products
- `products (uuid PK, user_uuid FK, sku unique, slug unique, ...)`
  - belongsTo `users`
  - morphToMany `categories` via `categorizables`
- `categories (uuid PK, id legacy, parent_id legacy, ...)`
  - tree relations by parent_id
  - morphedByMany `products` via `categorizables`
- `categorizables (category_uuid, categorizable_type, categorizable_uuid)`
  - links categories to product UUIDs (and potentially other morph types)

## Target Schema ERD (Locked Decision Alignment)
- `users (uuid PK)`
  - vendor users identified via role assignment (`model_has_roles` + `roles.name = vendor`)
- `stores (uuid PK, user_uuid FK UNIQUE NOT NULL, slug unique, ...)`
  - one vendor user -> one store (DB-enforced)
- `categories (uuid PK, parent_id/id tree, global taxonomy)`
  - admin-owned global tree only
- `store_categories (store_uuid FK, category_uuid FK, assigned_by_uuid FK nullable, timestamps)`
  - PK/unique: (`store_uuid`, `category_uuid`)
  - category set allowed for store
- `products (uuid PK, store_uuid FK NOT NULL, user_uuid legacy nullable/deprecated, leaf_category_uuid FK NOT NULL, ...)`
  - belongsTo `stores`
  - belongsTo `categories` via `leaf_category_uuid` (single leaf category)
  - optional transitional compatibility with existing category relation until cutover

## B) Current Authorization & Ownership Enforcement (Backend)
### Authorization Matrix
| Endpoint | Route/Auth | Ownership Rule Today | Enforcement Location |
|---|---|---|---|
| `GET /api/v1/product-management/products` | `auth:sanctum` | none (global listing) | `ProductController::index()` query has no actor scope |
| `GET /api/v1/product-management/products/{product}` | `auth:sanctum` | none | `ProductController::show()` no owner/store check |
| `GET /api/v1/product-management/products/{product}/edit` | `auth:sanctum` | none | `EditProduct::__invoke()` no owner/store check |
| `POST /api/v1/product-management/products` | `auth:sanctum` | ownership set as authenticated user UUID | `ProductController::store()` + strategy create mapping to `user_uuid` |
| `PUT/PATCH /api/v1/product-management/products/{product}` | `auth:sanctum` | owner-or-super-admin check | inline in `ProductController::update()` using `products.user_uuid` and `RoleType::SUPER_ADMIN` |
| `DELETE /api/v1/product-management/products/{product}` | `auth:sanctum` | not implemented in controller class | route exists via `apiResource`, `ProductController` has no `destroy()` |
| `GET /api/v1/product-management/categories` | `auth:sanctum` | none (global categories) | `CategoryController::index()` global `QueryBuilder::for(Category::class)` |
| `GET /api/v1/product-management/categories/{category}/specifications` | `auth:sanctum` | none (category-bound only) | `ViewSpecificationsController::__invoke()` by category payload arrays |
| `PATCH /api/v1/product-management/categories/{category}` | `auth:sanctum` | none (any authenticated actor can attempt) | `CategoryController::update()` validates + updates category |
| `POST /api/v1/vendor/{user}/stores` | `auth:sanctum` | store owner forced to route-bound user | `StoreController::store()` sets `user_uuid = {user}.uuid`, no role gate |
| `GET /api/v1/vendor/{user}/stores/{id}` | `auth:sanctum` | no API ownership logic | `StoreController::show()` placeholder view |
| `PUT/PATCH /api/v1/vendor/{user}/stores/{id}` | `auth:sanctum` | none | `StoreController::update()` empty |
| `DELETE /api/v1/vendor/{user}/stores/{id}` | `auth:sanctum` | none | `StoreController::destroy()` empty |

### Notes
- Route-level auth is consistently `auth:sanctum` for the above management endpoints.
- Ownership authority is fragmented and currently user-based (`products.user_uuid`), not store-based.

## C) Store-Category Assignment Capability (Backend)
### Result
Store-assigned-category capability is fully absent in current implementation.

### Evidence
1. No persistence:
- no `store_categories`/`category_store` migration.
- no `store_uuid` in categories.
- no store-category relation in `Store` or `Category` models.

2. No admin assignment API:
- Vendor route surface only exposes `stores` resource and no category assignment actions.
- ProductManagement routes expose category CRUD/specs but no store-category linking operations.

3. No enforcement during product mutation:
- create/update paths never verify category against store-assigned set (because set does not exist in persistence).

## Capability Gap List
1. Missing store-category linkage table/model relations.
2. Missing admin-only assignment endpoints (assign/sync/detach categories to store).
3. Missing server-side guard: vendor can only choose assigned categories.
4. Missing precondition gate: vendor must have store before product CRUD.
5. Missing store-based product ownership key (`products.store_uuid`).

## D) Vendor UI Behavior (Frontend)
### Category source
- Product create page calls `actionGetCategories({ filter: { rootOnly: true }, sort: "name" })`.
- `actionGetCategories` hits `/product-management/categories` via authenticated axios.
- No store context passed in query or path.

### Category selection and payload
- `useCategory` drives root/sub/subchild selection and fetches specs/attributes by selected category.
- `useCreateProduct` and `useUpdateProduct` map selected leaf as `category: selectedCategories.at(2)?.uuid`.
- Product form schemas require only category UUID; no `store_uuid` input.
- Product mutation actions send multipart form payload with category and variant fields; no store identifier.

### Store presence behavior
- Auth layout gates only on token.
- Dashboard shows advisory warning when vendor host and `!authUser?.store`.
- Product pages remain reachable even when store is missing.

## Vendor Flow Trace (Timeline)
1. Vendor opens `/products/create` under auth layout; only token is required.
2. Server page preloads category list from global categories endpoint.
3. User selects category path (root -> sub -> subchild); UI stores leaf UUID.
4. Form submit sends payload containing `category` UUID and product fields.
5. Backend stores product owner as `request->user()->uuid` and syncs selected category; no store-assignment validation.

## E) Migration Safety Plan (No Implementation)
### Phase 0: Preconditions Audit
- Identify vendor users via role mapping (`roles` + `model_has_roles`, role name `vendor`).
- Detect users with:
  - no store,
  - more than one store (possible because `stores.user_uuid` not unique),
  - products with user_uuid but unresolved store mapping.

### Phase 1: Backfill default stores for missing vendor stores
- Deterministic store naming strategy (example):
  - `name = "Default Store " + first8(user_uuid)`
  - `slug = "default-store-" + first12(user_uuid)`
  - `email/phone` deterministic placeholders only if business constraints require non-null uniqueness and no real data exists.
- Guarantee idempotency:
  - upsert by `user_uuid` where possible.

### Phase 2: Enforce one-store-per-vendor precondition
- Resolve multi-store users with deterministic canonical choice before uniqueness lock:
  - rule example: earliest `created_at`, tie-breaker lexical `uuid`.
- Add unique index on `stores.user_uuid` only after cleanup.

### Phase 3: Add store ownership to products (non-breaking)
- Add nullable `products.store_uuid` FK.
- Backfill by join: `products.user_uuid -> stores.user_uuid`.
- For ambiguous users (if unresolved), stop enforcement rollout and produce exception list.

### Phase 4: Introduce store-category assignment pivot
- Add `store_categories(store_uuid, category_uuid)` with FK constraints + unique pair index.
- Safe default for existing behavior:
  - seed each store’s allowed categories from categories currently used by that store’s products.
  - optional broader bootstrap (all leaf categories) only if business accepts wide initial access.

### Phase 5: Enforce runtime restrictions
- Product create/update must reject categories not in `store_categories` for actor store.
- Vendor without store must be blocked from product CRUD at API layer.
- Preserve admin/super-admin bypass for management operations.

### Phase 6: Tighten schema
- Make `products.store_uuid` non-null after verification.
- Introduce single canonical product leaf category FK (`leaf_category_uuid`) and deprecate compatibility path when migration completes.

## No-Break Guarantees
1. Existing products remain editable by ensuring store assignment backfill and category-allowlist seeding from existing product categories before enforcement.
2. Enforcement gates are enabled only after:
  - all vendor users have deterministic store mapping,
  - all products have mapped `store_uuid`,
  - each store has allowlist entries covering its existing product categories.
3. Rollback-safe sequencing: additive columns/tables first, validation checks later, non-null/strict constraints last.

## Proposed Invariants (For Future Ratification, Not Applied Yet)
1. Vendor product mutation requires resolvable vendor store.
2. Product ownership authority is store-based (`products.store_uuid`), not user-based.
3. Product category authority is exactly one leaf category per product.
4. Vendor-selected category must be member of store assigned category set.
5. Categories remain global taxonomy; store assignment references global category UUIDs without duplicating category trees per store.

## Evidence Index (Primary Files)
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2025_11_16_010408_create_stores_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2025_12_28_011748_update_stores_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_03_093850_create_products_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_03_30_223624_create_categories_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_20_071519_create_categorizables_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewSpecificationsController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/layout.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/create/page.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/category.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/server/DashboardContainer.tsx`
