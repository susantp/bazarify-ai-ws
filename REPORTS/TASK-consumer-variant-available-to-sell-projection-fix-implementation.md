# Implementation

- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php`.
- Removed `Variant::ATTR_AVAILABLE_TO_SELL` from the SQL `select(...)` list for product detail variants.
- The payload should continue exposing `available_to_sell` through `Variant` model appends once variants are hydrated from the real persisted columns.
