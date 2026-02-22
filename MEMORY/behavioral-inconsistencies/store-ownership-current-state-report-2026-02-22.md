## Date
2026-02-22

## Scope
- Backend/API: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
- Backend/API: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
- Backend/API: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`
- Vendor frontend: `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
- Vendor frontend: `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
- Vendor frontend: `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/**`

## Preflight Files Read (Phase 0)
- `invariants.md`
- `behavior-anchors.md`
- `change-log.md`
- `README.md`
- `behavior-map.md`

## Relevant Prior Reports Read
- `delivery-destination-canonicalization-gap.md` (pattern reference for canonicalization framing)
- `capability-based-access-implementation-2026-02-18.md` (ownership framing pattern)

## System Map (Modules Involved)
- Product mutation/read APIs:
  - `Modules/ProductManagement/routes/api.php`
  - `Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
  - `Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- Category APIs:
  - `Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- Store APIs:
  - `Modules/Vendor/routes/v1/store.php`
  - `Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- Data model anchors:
  - `Modules/ProductManagement/app/Models/Product.php`
  - `Modules/ProductManagement/app/Models/Category.php`
  - `Modules/Vendor/app/Models/Store.php`
  - `Modules/AuthManagement/app/Models/User.php`
  - product/category/store/user migrations under each module
- Vendor product/store client flow:
  - `src/modules/product.management/actions/product.ts`
  - `src/modules/product.management/hooks/useCreateProduct.ts`
  - `src/modules/product.management/hooks/useUpdateProduct.ts`
  - `src/modules/vendor/domain/store-actions.ts`
  - `src/modules/dashboard/components/server/DashboardContainer.tsx`

## Current ER Model Summary (Text)
1. `users`
- Key: `uuid` (PK)
- Relevant fields: `email`, `phone`, auth metadata
- Relationships:
  - `User hasOne Store` via `User::store()` in `Modules/AuthManagement/app/Models/User.php`

2. `stores`
- Key: `uuid` (PK)
- FK: `user_uuid -> users.uuid` (nullable FK in migration)
- Relevant fields: `name`, `slug`, `email` (unique), `phone` (unique)
- Relationships:
  - `Store belongsTo User` via `Store::owner()`
- Note: no DB uniqueness on `stores.user_uuid`; one-store-per-user is not enforced at schema level.

3. `products`
- Key: `uuid` (PK)
- FK: `user_uuid -> users.uuid`
- Relevant fields: `sku` (unique), `slug` (unique), `type`, `status`, `base_price`
- Relationships:
  - `Product belongsTo User` via `Product::user()`
  - No `store_uuid/store_id` column and no Product->Store relation.

4. `categories`
- Key: `uuid` (PK), legacy `id`, `parent_id`
- No `store_uuid/store_id` column.
- Relationships:
  - Global category tree via `parent_id`.
  - Many-to-many polymorphic with products via `categorizables`.

## Authorization Matrix (Current State)
| Action | Layer enforcing rule | Field used for ownership | Admin override mechanism |
|---|---|---|---|
| Product create (`POST /product-management/products`) | Auth middleware + controller sets owner | `request->user()->uuid -> products.user_uuid` | None explicit; any authenticated actor can create |
| Product update (`PUT/PATCH /product-management/products/{product}`) | Inline check in `ProductController::update` | `products.user_uuid == auth()->user()->uuid` | `hasRole(super-admin)` bypasses owner check |
| Product edit payload (`GET /product-management/products/{product}/edit`) | No ownership check in controller | None | Not applicable (no check present) |
| Product show (`GET /product-management/products/{product}`) | No ownership check in controller | None | Not applicable (no check present) |
| Product index (`GET /product-management/products`) | Query builder only, no scope by actor | None | Not needed because no scope exists |
| Product delete (`DELETE /product-management/products/{product}` route exists by apiResource) | No `destroy` in `ProductController` | N/A | N/A |
| Category update (`PATCH /product-management/categories/{category}`) | Validation only | None | None |
| Store create (`POST /vendor/{user}/stores`) | Auth middleware + `StoreController::store` using route `{user}` | `stores.user_uuid` forced from route-bound `User` | None explicit; no role gate in controller |

## Vendor UI/API Assumptions
1. Product create/update payload
- Files:
  - `src/modules/product.management/hooks/useCreateProduct.ts`
  - `src/modules/product.management/hooks/useUpdateProduct.ts`
  - `src/modules/product.management/config/schemas/product.ts`
- Observed payload fields: `type`, `sku`, `name`, `base_price`, `description`, `highlights`, `box_items`, `category`, variants/images.
- `store_id` is not sent.
- `vendor_id/user_uuid` is not sent from vendor UI; backend derives ownership from bearer user in create path.

2. Store context in vendor app
- `src/modules/dashboard/components/server/DashboardContainer.tsx` shows a warning card if `!authUser?.store`.
- This is advisory UI, not a navigation/auth gate for product pages.
- Product create page (`src/app/(auth)/products/create/page.tsx`) has no store-existence precondition; it directly loads categories and renders create form.

3. Store creation API call shape
- `src/modules/vendor/domain/store-actions.ts` posts to `vendor/${authUserRedis.uuid}/stores`.
- Route user UUID is provided from session auth user, not selected store context.
- Current flow implies single-store UX intent but no hard backend ownership contract for product->store.

## Root Cause Statement
Current implementation models product ownership by `products.user_uuid` (vendor user identity), not by store identity. Store exists as a parallel profile object (`stores.user_uuid`) and is not connected to products/categories through foreign keys or policy checks.

As a result, intended domain `Store -> Categories -> Products` is not represented in persistence or authorization authority. Ownership logic is fragmented and partial:
- create uses authenticated user UUID assignment,
- update uses inline owner/super-admin check,
- list/show/edit are not scoped by owner/store,
- categories are global (not store-scoped).

## Gap Analysis vs Target Store-Based Model
1. Product missing store FK
- Evidence:
  - products migration has `user_uuid` FK only.
  - `Product` model has `belongsTo(User)` only.
- Risk:
  - Cannot enforce store-level isolation or future multi-store policy.

2. Category missing store FK
- Evidence:
  - categories migration has no store column.
  - category controller queries global category tree.
- Risk:
  - No store-specific taxonomy; cross-store category coupling by default.

3. Ownership enforcement is not centralized
- Evidence:
  - `ProductController::update` has inline check with TODO “move permission logic to policies”.
  - create/show/index/edit paths lack equivalent ownership gates.
- Risk:
  - Divergent behavior per endpoint and easier authorization drift.

4. Vendor without store can still mutate products (server-side contract)
- Evidence:
  - Product create/update controllers do not check store existence.
  - Vendor auth layout checks only token; no store-required redirect.
  - Dashboard warning is informational only.
- Risk:
  - Domain rule “vendor must have store before listing products” is not enforced.

5. Admin override semantics incomplete/implicit
- Evidence:
  - only update path checks `RoleType::SUPER_ADMIN` explicitly.
  - no symmetric admin/vendor scoping policy across index/show/edit/create.
- Risk:
  - Inconsistent operator visibility and mutation semantics.

6. Store uniqueness per vendor not hard-enforced in DB
- Evidence:
  - `stores.user_uuid` FK exists but no unique index on `user_uuid`.
- Risk:
  - “exactly one store per vendor” is convention, not guaranteed.

## Canonical Ownership Rule (Target Design)
- Vendor must have exactly one store (current scope).
- Product must belong to store (`products.store_uuid`).
- Category must belong to store (`categories.store_uuid`) unless explicitly declared global catalog.
- Vendor can mutate only when `actor.store.uuid == model.store_uuid`.
- Admin/super-admin can mutate all stores.

## Enforcement Layer (Single Authority)
- Recommended single authority: Laravel Policies for `Product` and `Category`.
- Controller/service should call policy abilities (`viewAny/view/create/update/delete`) and remove duplicated inline ownership checks.
- Route middleware remains coarse auth; ownership decisions are policy-only.

## Data Model Adjustments (Plan Only)
1. Add `store_uuid` to `products` with FK to `stores.uuid` (nullable first for migration safety).
2. Backfill existing products by joining `products.user_uuid -> stores.user_uuid`.
3. Add `store_uuid` to `categories` if categories are intended store-owned; otherwise explicitly document categories as global and avoid ambiguous hybrid behavior.
4. Add unique index on `stores.user_uuid` for one-store-per-vendor invariant.
5. After backfill, make `products.store_uuid` non-null and update model relations (`Product belongsTo Store`, `Store hasMany Product`).

## API Contract Strategy
- Client must not send trusted ownership fields (`store_uuid`, `user_uuid`).
- Backend derives store from authenticated vendor user context.
- For create/update, backend ignores/rejects ownership identifiers from payload.

## Phased Rollout Plan (Deterministic)
1. Additive schema phase:
- introduce `products.store_uuid` (nullable), optional `categories.store_uuid`, and `stores.user_uuid` unique constraint (after data cleanup precheck).

2. Backfill phase:
- map existing product rows to store via `products.user_uuid -> stores.user_uuid`.
- generate drift report for rows without resolvable store.

3. Read-scope phase:
- policy `viewAny/view` enforces vendor store scope; admin bypass explicit.
- index/show/edit endpoints switched to policy-scoped queries.

4. Write-scope phase:
- policy `create/update/delete` enforces store ownership.
- require vendor store existence before product/category mutations.

5. Lockdown phase:
- make `products.store_uuid` non-null.
- remove legacy user-based ownership checks from controllers once policy + store ownership is authoritative.

## Drift Checks Performed
- Ownership/relationship grep across backend models and migrations:
  - `store_id|store_uuid|user_uuid|belongsTo|hasOne|hasMany`
- Route/controller trace:
  - product/category/vendor route files and controllers.
- Vendor payload trace:
  - product actions + create/update hooks + zod schemas.
- Store onboarding check:
  - dashboard/auth layout/store action files.
- No backend/vendor code changes were made in this task.
