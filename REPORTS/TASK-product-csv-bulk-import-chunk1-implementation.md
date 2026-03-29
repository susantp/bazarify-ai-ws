# Product CSV Bulk Import Chunk 1 Implementation

## Scope
- backend import foundation only
- no vendor UI yet
- no CSV row parsing yet
- no real product writes yet

## Implemented
- added backend import-session model:
  - `product_imports`
- added backend row-staging model:
  - `product_import_rows`
- added import statuses and row statuses
- added upload/status endpoints for import packages
- persisted uploaded CSV and optional ZIP package on backend storage
- added target-store semantics for admin imports
- enforced vendor store-readiness and sellable-category readiness before import upload can start

## Important Policy Locked
- bulk import does not create categories
- bulk import does not bootstrap store readiness
- import only targets products for an already existing store
- later row validation/processing must only accept categories already present in the system and already authorized for that target store

## Key Files
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/ProductImport.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/ProductImportRow.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductImportPolicy.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductImportRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_03_30_220000_create_product_imports_table.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_03_30_220100_create_product_import_rows_table.php`

## Next Chunk
- CSV template and preflight validation over staged rows
