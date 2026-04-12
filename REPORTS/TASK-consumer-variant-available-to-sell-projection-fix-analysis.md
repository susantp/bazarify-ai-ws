# Analysis

- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php` selected `Variant::ATTR_AVAILABLE_TO_SELL` in the variant relation query.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php` defines that field as an accessor-backed appended attribute, not a persisted database column.
- PostgreSQL therefore attempted to read `variants.available_to_sell` and failed.

## Interpretation

- The correct fix is to remove the appended attribute from the SQL select list.
- `available_to_sell` should still appear in serialized output through the model appends/accessor after hydration.
