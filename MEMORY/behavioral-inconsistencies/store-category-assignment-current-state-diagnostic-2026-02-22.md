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
- `store-ownership-current-state-report-2026-02-22.md`

## System Map (Modules Involved)
- Product/category routes and controllers:
  - `Modules/ProductManagement/routes/api.php`
  - `Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - `Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
  - `Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
  - `Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
- Store routes/controllers:
  - `Modules/Vendor/routes/v1/store.php`
  - `Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- Core persistence:
  - `Modules/ProductManagement/database/migrations/2025_03_30_223624_create_categories_table.php`
  - `Modules/ProductManagement/database/migrations/2025_04_20_071519_create_categorizables_table.php`
  - `Modules/Vendor/database/migrations/2025_11_16_010408_create_stores_table.php`
  - `Modules/Vendor/app/Models/Store.php`
  - `Modules/ProductManagement/app/Models/Category.php`
- Vendor UI/API:
  - `src/modules/product.management/actions/category.ts`
  - `src/modules/product.management/hooks/useCategory.ts`
  - `src/modules/product.management/hooks/useCreateProduct.ts`
  - `src/modules/product.management/hooks/useUpdateProduct.ts`
  - `src/modules/product.management/components/client/product/Create.tsx`
  - `src/modules/product.management/components/client/product/Edit.tsx`
  - `src/modules/vendor/domain/store-actions.ts`
  - `src/modules/dashboard/components/server/DashboardContainer.tsx`
  - `src/modules/core/components/server/AppSidebar.tsx`

## Store↔Category Persistence (Current State)
### Direct result
No store-category assignment persistence was found.

### Evidence
1. No pivot/table/model evidence for store-category assignment
- No migration or model references found for `store_categories`, `category_store`, `assigned_categories`, `allowed_categories`, `permitted_categories`, `store_category`.
- `Category` model has product morph relation only (`products()` via `categorizables`) and no `stores()` relation.
- `Store` model has `owner()` only and no category relation.

2. Existing category linkage is product-level only
- `categorizables` table: (`category_uuid`, `categorizable_type`, `categorizable_uuid`) in `2025_04_20_071519_create_categorizables_table.php`.
- This links categories to polymorphic entities (products), not stores.

3. `store_uuid/store_id` not present in category/product ownership chain
- Only occurrence in backend code is store model constant + comment in products migration TODO.
- No `store_uuid` FK on categories or products in current schema.

## Store↔Category ER Snippet (Linkage Only)
- `stores`:
  - key: `uuid`
  - owner FK: `user_uuid -> users.uuid`
- `categories`:
  - key: `uuid`
  - no `store_uuid`
- store-category linkage table:
  - **not present**
- effective linkage:
  - **none** (`Store` does not own/assign categories in persistence)

## Assignment Endpoints (Admin) — Current State
### Expected (per business rule)
An endpoint for super-admin assigning categories to stores (attach/sync/detach).

### Actual
No assignment endpoint found in Vendor/ProductManagement route/controller surface.

### Evidence
- Vendor store routes expose only `Route::apiResource('stores', StoreController::class)` under `/api/v1/vendor/{user}`.
- `StoreController` implements `store` creation only; no category assignment methods.
- No route/controller methods with assign/sync/attach/detach semantics for store-category linkage.

## Category Fetch Endpoints Used By Vendor
### Endpoint paths
- Vendor UI calls `/product-management/categories` via `actionGetCategories`.
- Backend route is mounted under `/api/v1/product-management/categories`.
- Specifications endpoint: `/api/v1/product-management/categories/{category}/specifications`.

### Server scoping behavior
- `CategoryController::index` uses global `QueryBuilder::for(Category::class)` with root/leaf/trashed filters.
- No store context input, no store join, no auth-user store scoping in query.

### Conclusion
Vendor fetches global categories, not store-assigned categories.

## Product Create/Update Enforcement Trace (Category Allowed Set)
### Product create
- Validation:
  - `CreateProductRequest` requires `'category' => ['required', 'string']`.
- Persistence:
  - `ProductController::store` resolves strategy and calls create with authenticated user UUID.
  - `RetailProductStrategy::create` syncs category to product (`$productModel->categories()->sync([$data['category']])`).
- Missing check:
  - No validation/policy/service check that chosen category belongs to vendor store-assigned set.

### Product update
- Validation:
  - `UpdateProductRequest` requires `'category' => ['required', 'string']`.
- Persistence:
  - `RetailProductStrategy::update` syncs category similarly.
- Ownership check present but unrelated:
  - `ProductController::update` checks owner UUID/super-admin role for product ownership.
- Missing check:
  - No store-category assignment check before syncing category.

### Server-side enforcement verdict
Rule “vendor may only create products in store-assigned categories” is **not enforced server-side** in current implementation.

## Vendor UI Behavior (Category Selection Mechanics)
1. Category list source
- Product create page and edit page receive categories from `actionGetCategories` (global list).
- UI applies only client-side text filtering (`name.includes(...)`) for root/sub/subchild display.

2. Category selection/payload mapping
- `useCategory` keeps selected category path and fetches specs/attributes by chosen category slug/uuids.
- `useCreateProduct` and `useUpdateProduct` submit selected leaf category UUID as `category`.
- No store-aware filtering in hook/component logic.

3. Store presence
- Dashboard shows warning card when vendor has no store (`!authUser?.store`), but this is advisory UI.
- Product pages are still available in auth layout; no hard redirect/gate based on store assignment.

### UI verdict
Vendor UI currently allows selecting from global categories and does not enforce store-assigned category restrictions.

## Assignment Authority Matrix
| Concern | Canonical authority today | Evidence | Risk |
|---|---|---|---|
| Who assigns categories to store? | No implemented authority (missing capability) | No store-category persistence or assignment endpoints found | Manual admin assignment rule cannot execute in code; process drift/manual inconsistency |
| Who validates product category is allowed for store? | No implemented authority | Create/update requests + controller/strategy paths have no store-assignment check | API-level bypass: any authenticated vendor can use any category UUID |
| Where is store context derived? | Store can be derived as `auth user -> store` in vendor session/store creation flow, but not used by product/category APIs | `store-actions.ts`, dashboard `authUser?.store` warning, store create endpoint `/vendor/{user}/stores` | Missing store enforcement edge: vendor without store can still operate in product/category flows |

## Admin Workflow vs Vendor Workflow (Today)
### Admin
- Admin UI has categories/products pages via sidebar host-based menu.
- No explicit admin-only store-category assignment workflow exists in backend route/controller layer.

### Vendor
- Vendor UI has same category/product access surface (host-based menu variant).
- Product creation uses global category list and submits selected category directly.
- No server/store-scoped restriction in category fetch or product mutation.

## Risks + Confirmed Gaps
1. Business rule gap: “store has assigned categories” is not represented in DB.
2. Authorization gap: category restriction is absent in create/update flows.
3. Operational gap: “super-admin assigns categories manually” has no endpoint contract.
4. Consistency gap: store existence is advisory in UI, not mutation gate in API.

## Suggested Invariants (Plan Only, No Implementation)
1. Vendor must have a store before product create/update.
2. Product category UUID must belong to store-assigned category set.
3. Store-category assignment must be canonicalized in backend persistence (pivot table + FKs + unique constraint).
4. Admin/super-admin is sole authority for assignment mutation; vendor has read-only access to assigned categories.
5. Category fetch endpoint for vendor product flow must return store-scoped categories (server-side), not global categories.

## Drift Checks Performed
- Targeted grep for store-category linkage terms across backend modules.
- Route/controller trace for Vendor and ProductManagement modules.
- Migration/model inspection for `stores`, `categories`, `categorizables`.
- Vendor product flow trace for category fetch, selection, payload mapping.
- No application code was modified in backend/vendor repos during this investigation.
