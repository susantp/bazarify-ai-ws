# Analysis

- The reported failure is a PostgreSQL query error against `variants.available_to_sell`.
- In `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`:
  - `ATTR_AVAILABLE_TO_SELL` is an accessor-backed appended attribute
  - it is not a persisted column
- In `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php`, that attribute was added to a SQL `select(...)` list as if it were a real column.

## Interpretation

- The root problem is not just one bad field name.
- The repeated mistake class is semantic drift between:
  - persistence fields (`COL_*`)
  - derived/appended attributes (`ATTR_*`)
- Eloquent makes appended attributes look first-class on serialized models, which makes it easy to forget they do not exist at SQL selection time.
