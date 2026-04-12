# Implementation

- Vendor edit flow in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts` now:
  - blocks committing a different category while editing
  - tracks removed persisted product-image UUIDs locally
  - tracks removed persisted variant-image UUIDs locally
  - appends those UUID lists only when the update request is submitted
- Vendor edit UI now explains that:
  - category reassignment is unavailable in edit
  - persisted image removals are staged locally and apply on save
- Backend update contract now accepts:
  - `removed_product_image_uuids`
  - `variants[*].removed_image_uuids`
- Backend update persistence deletes only owner-bound images referenced by those UUID lists during the update transaction.
- Added focused backend tests for draft-local product-image and variant-image removals on update, and aligned two existing update-contract tests with the current field-keyed validation response shape.
