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
