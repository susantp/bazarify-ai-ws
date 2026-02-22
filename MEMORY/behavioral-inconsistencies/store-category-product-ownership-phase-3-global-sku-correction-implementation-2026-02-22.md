# Store-Category-Product Ownership Phase 3: Global SKU Correction (2026-02-22)

Supersedes: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-sku-hard-enforcement-implementation-2026-02-22.md`

## Date
2026-02-22

## Scope
- Repo: `/Users/apache/techbizz/bazzarify-docker/src/backend`
- Module: `Modules/ProductManagement/**`

## Correction Summary
Phase 3 store-scoped product SKU model was corrected to marketplace-global SKU uniqueness.

Applied correction goals:
- `UNIQUE(products.sku)` globally
- deterministic server-side SKU allocation
- transactional/concurrency-safe allocation
- no uniqueness dependency on `store_uuid`
- backward compatibility for existing explicit SKUs

## Code Changes
1. Added global allocator service:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/GlobalProductSkuAllocator.php`
- behavior:
  - transactional counter allocation using table `global_product_sku_counter`
  - `lockForUpdate` on singleton counter row (`id=1`)
  - deterministic format: `PRD-##########`

2. Corrective migration to global uniqueness:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_23_040000_correct_product_sku_to_global_unique.php`
- behavior:
  - create `global_product_sku_counter`
  - drop `products_store_uuid_sku_unique`
  - add `products_sku_unique`
  - drop `store_product_sku_counters`

3. Product create request uniqueness reverted to global:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- `Rule::unique('products', 'sku')` without store scope filter.

4. Product persistence strategy switched to global allocator:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- server allocates global SKU when top-level SKU omitted.

5. Tests updated for global contract:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php`
  - deterministic global sequence assertion (`PRD-\d{10}`)
  - duplicate SKU rejected across different stores
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Unit/Services/Strategies/RetailProductCreationStrategyTest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Unit/Services/Strategies/RetailProductCreationStrategyEdgeCaseTest.php`

## Verification
1. Migration
- `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan migrate --force`
- PASS

2. Targeted SKU behavior test
- `docker compose -f ../../docker-compose-dev.yaml exec -e XDEBUG_MODE=off frankenphp php -d memory_limit=1024M artisan test --filter="ProductStoreOwnershipEnforcementTest" -vvv`
- PASS

3. Static/style
- `docker compose -f ../../docker-compose-dev.yaml exec frankenphp sh -lc "vendor/bin/pint --test"`
- PASS
- `docker compose -f ../../docker-compose-dev.yaml exec frankenphp sh -lc "vendor/bin/phpstan analyse --memory-limit=512M"`
- PASS

4. Full backend tests
- `docker compose -f ../../docker-compose-dev.yaml exec -e XDEBUG_MODE=off frankenphp php -d memory_limit=1024M artisan test -vvv`
- PASS (`85 passed, 3 skipped`)

5. Runtime refresh
- `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan octane:reload`
- PASS

## Notes
- Variant SKU policy remains unchanged (still globally unique by existing variant schema).
- This correction intentionally preserves product ownership (`store_uuid`) for authorization scope while decoupling SKU uniqueness from store scope.
