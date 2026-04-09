# Problem Statement
The migration baseline now needs the concrete Phase 0 design: an explicit trust contract from the current Laravel/vendor boundary into Spring Boot, plus a tightly scoped first endpoint set for the first Spring-owned module slice.

## Confirmed Facts
- Vendor server actions currently authenticate to the Laravel backend with a bearer token resolved from the vendor app's own encrypted `session` cookie:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/data/lib/auth-lib.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`
- The vendor app's local `session` cookie is a JOSE-signed application cookie that stores the upstream bearer token and user UUID for vendor-side server actions; it is not the same thing as Laravel's internal session storage.
- Spring Security official docs support:
  - JWT bearer tokens for custom APIs
  - custom bearer-token header resolution
  - authority extraction from JWT claims
- Product-management routes already expose a bounded read slice under authenticated middleware:
  - `GET /product-management/products`
  - `GET /product-management/products/{product}`
  - `GET /product-management/products/{product}/edit`
  - `GET /product-management/categories/assigned`
  - `GET /product-management/categories/{category}/view-parent-recursive`
  - `GET /product-management/categories/{category}/specifications`
- Vendor frontend code already consumes these through a narrow action layer:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/category.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/specification.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/attribute.ts`
- Product scope for vendors is currently backend-owned in policy/controller logic:
  - `ProductPolicy::viewAny/view/create/update/delete/assignCategory`
  - `ProductController::applyVendorScope()`
- Vendor product edit bootstrap already depends on a server-built category authoring context:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewAuthoringContextController.php`

## Assumptions
- The first Spring slice should avoid multipart writes, imports, and queue-backed processing until read parity is proven.
- The trusted identity contract can be carried by the vendor app or a dedicated gateway/BFF layer without exposing its signing secret to browsers.

## Root Cause Analysis
- The migration now hinges on one architecture question: how Spring determines actor identity and authorization context for requests that are currently authenticated against Laravel.
- Reusing the current vendor-server boundary is lower risk than trying to teach Spring to understand Laravel session internals.
- The first migration slice must use endpoints where:
  - frontend call sites are narrow
  - ownership rules are clear
  - response contracts are already server-composed
  - rollback to Laravel is simple

## Affected Modules
- Vendor auth/session boundary:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/data/lib/auth-lib.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`
- Product-management frontend action layer:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/**`
- Product-management backend authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewAuthoringContextController.php`

## Solution Strategy
- Use a short-lived signed internal JWT as the Spring trust contract.
- Keep Laravel or the vendor trusted server boundary as the issuer during transition.
- Carry only the claims Spring needs to reproduce current admin/vendor policy decisions.
- Limit the first Spring slice to read endpoints that support vendor product listing, viewing, editing bootstrap, and assigned-category authoring context.

## Side Effects
- Spring will become an explicit resource server for internal admin/vendor requests before it becomes an auth issuer.
- The vendor app will eventually need a routing layer that decides whether a route resolves to Laravel or Spring, but that is later implementation work.

## Verification Steps
- Read the current vendor auth/session implementation and product-management route/action/controller files.
- Verify Spring Security bearer-token customization and custom JWT support from official docs.
