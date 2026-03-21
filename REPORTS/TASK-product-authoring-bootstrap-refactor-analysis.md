# Product Authoring Bootstrap Refactor Analysis

Date: 2026-03-22

## Confirmed Facts
- Vendor edit page currently creates unresolved server-action promises in [/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/edit/page.tsx](/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/edit/page.tsx).
- The client `Edit` surface suspends only on root categories, while product hydration happens later via `productPayloadPromise.then(...)` inside [/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts](/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts).
- Edit hydration then triggers a second async fan-out through `loadProductCategoryContext`, which currently calls:
  - `actionViewCategorySpecifications`
  - `actionGetAttributes`
- The stale backend eager load of `Product::user` was a real defect, but it only explains the toast failure. It does not explain the loading/hang shape by itself.
- Backend edit payload in [/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php) still returns only:
  - `product`
  - `categoryAncestors`
- Vendor route config already carries an unused `viewParentRecursive` path in [/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/category.ts](/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/category.ts), which is a better reuse point than inventing a second overlapping category bootstrap route.

## Architectural Reading
- Current edit initialization is a layered choreography:
  1. server page constructs unresolved promises
  2. client suspends on only one of them
  3. client effect resolves product payload
  4. client effect fans out more server actions for category context
  5. local variant/specification state hydrates afterward
- That shape is brittle for this stack because vendor data access is server-action based and session-cookie bound. It increases susceptibility to hung initialization and makes error handling non-deterministic.
- Redis/cache can optimize repeated category context reads later, but it does not fix the current request choreography problem.

## Direction
- Initial create/edit render should be deterministic and server-resolved.
- Category authoring context should be a single backend contract, not two client-triggered server actions.
- Create flow should adopt the same resolved bootstrap pattern where possible so authoring initialization stops drifting between create and edit.

## Chunk Boundary
- Chunk 1:
  - backend category authoring-context endpoint
  - backend edit payload enriched with authoring context
  - vendor create/edit pages pass resolved payloads, not unresolved promises
- Later chunk:
  - optional cache/redis optimization if category authoring context becomes hot enough to justify it
