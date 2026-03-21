# Behavior Map

Last initialized: 2026-02-16

## Scope Classification Rules

### Auth Boundary Behavior
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/**`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`

Behavior to verify:
- token source and propagation headers
- auth middleware access level
- unauthorized handling and redirect/session clear semantics

### Consumer Domain API Surface
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/consumers/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/routes/api.php`

Behavior to verify:
- response payload shape for home/search/product/vendor/cart/order endpoints
- cart/order side effects and status ordering
- protected route token requirements

### Vendor/Admin API Surface
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/**/routes/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/**/actions/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Marketing/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`

Behavior to verify:
- namespace/path alignment (`/product-management`, `/marketing`, `/order-management`, `/vendor`)
- RBAC/auth middleware constraints
- data management semantics for products/categories/orders/sliders/store

### Response Envelope And DTO Contract
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/Http/Middleware/MeasureExecutionTime.php`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/schemas/**`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/jsonResponse.utils.ts`

Behavior to verify:
- presence/shape of `data` and `metaData`
- `metaData.error/errorCode` semantics
- executionTime attachment behavior

### Cross-Service Communication Graph
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-app/modules/core/configs/app.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/redis.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/domain/actions/actionRedis.ts`

Behavior to verify:
- graph remains `mobile -> consumer -> api` for consumer flows
- vendor redis usage remains session-user cache adjunct only
- no direct consumer mobile-to-api path introduction

### Vendor Store Ownership And Product Scope (Discovered 2026-02-22)
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_03_093850_create_products_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_03_30_223624_create_categories_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/Store.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`

Behavior to verify:
- product/category ownership authority is store-scoped (target), not fragmented user-scoped checks
- vendor product mutation requires resolvable vendor store context
- admin override is explicit and centralized in one authorization authority

### Store-Category Assignment Contract (Discovered 2026-02-22)
Mapped files/patterns:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/store.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_20_071519_create_categorizables_table.php`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/category.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewAuthoringContextController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/CategoryAuthoringContextBuilder.php`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`

Behavior to verify:
- store-category assignment persistence exists and remains FK-constrained
- admin assignment endpoint exists and remains role-gated
- vendor category fetch in product flow remains store-scoped server-side via assigned-category endpoint
- product create/update continues enforcing selected category in store-assigned set
- store creation onboarding may bootstrap `store_categories`, but product/runtime authority still resolves from `store_categories`, not from the onboarding set tables directly
- vendor store setup surfaces only store types that have an active onboarding set with categories
- store creation snapshots the selected store type's active onboarding categories synchronously
- store-scoped product-authoring entry uses prerequisite interruption flow regardless of host instead of intent-losing redirect
- product-authoring readiness is distinct from store existence:
  - no-store users route to `/store-required`
  - zero-category stores route to remediation
  - only stores with assigned runtime categories can stay in product authoring
- variant create/update flow preserves stable draft identity between hydration, editing, and payload serialization
- product edit bootstrap must not depend on post-mount server-action fan-out for category specifications/attributes
- category authoring context should be loaded through one backend contract and reused by both create and edit flows
