# Product CSV Bulk Import Chunk 2 Implementation

## Scope
- backend template and preflight only
- no vendor UI yet
- no real product writes yet

## Implemented
- added backend sample CSV template download endpoint
- kept runtime parsing native with SPL CSV instead of adding a new import package
- added staged preflight validation over uploaded imports
- persisted row-level validation output into `product_import_rows`
- added row review endpoint for later UI pagination
- validated:
  - required headers
  - grouped product row consistency by `import_key`
  - sellable category existence
  - target-store category authority
  - category-linked attribute names
  - existing attribute values by label/code
  - duplicate variant combinations within a product group
  - duplicate product/variant SKUs in CSV and database
  - referenced image filenames against uploaded ZIP contents

## Important Policy Locked
- admin imports still respect target-store category authority
- import categories are resolved from existing system slugs only
- category attributes and attribute values are resolved from existing system records only
- template/download routes are allowed through the JSON-only API middleware because this is a file response, not a JSON API payload

## Key Files
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/StoreCategoryAuthorityService.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Middleware/EnsureAcceptJson.php`

## Next Chunk
- process validated rows into real products and variants through the existing backend authoring path
