# Verification

- Confirmed in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php` that:
  - `ATTR_AVAILABLE_TO_SELL` is appended via accessor
  - no physical `available_to_sell` column is defined there
- Confirmed in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php` that the failure class comes from selecting the appended attribute as if it were a database column.
- Confirmed the new brain rule is persisted in invariants, behavior anchors, and change log.
