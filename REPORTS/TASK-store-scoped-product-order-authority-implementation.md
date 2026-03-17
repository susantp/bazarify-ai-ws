# Task
Store-scoped product and order authority cleanup: implementation

## Scope Completed
- make `store_uuid` the canonical product authority anchor
- replace product pseudo-ownership-by-user with explicit audit fields
- snapshot order-item authority by store instead of treating vendor user UUID as the primary processing boundary
- preserve user audit on products and order items without letting audit fields masquerade as business authority

## Backend Changes
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_03_18_120000_replace_product_owner_with_explicit_audit_fields.php`
  - renames `products.user_uuid` to `created_by_user_uuid`
  - adds nullable `updated_by_user_uuid`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
  - `store_uuid` remains the business authority field
  - `created_by_user_uuid` and `updated_by_user_uuid` become explicit audit fields
  - `createdBy` / `updatedBy` relations replace the old pseudo-owner relation
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductCreateData.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductUpdateData.php`
  - now serialize explicit audit attributes instead of `user_uuid` ownership
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
  - create writes `created_by_user_uuid`, `updated_by_user_uuid`, and resolved `store_uuid`
  - update preserves creator and stamps updater
  - backup restore supports both new audit fields and legacy owner fallback
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - index/show payloads now expose `createdBy` / `updatedBy`
  - fixed `ProductStatus` import during resumed verification
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/factories/ProductFactory.php`
  - now seeds creator audit instead of pseudo-owner
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
  - order-item authority snapshot now resolves:
    - `store_uuid` from the product store
    - `created_by_user_uuid` from the product creator, with store owner as audit fallback
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/factories/OrderItemFactory.php`
  - order-item fixtures now snapshot both store authority and creator audit
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Console/BackfillStoreCategoryProductFoundation.php`
  - updated for creator audit field references
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_03_18_180000_replace_order_item_vendor_owner_with_store_authority_and_audit_fields.php`
  - renames `order_items.user_uuid` to `created_by_user_uuid`
  - adds nullable `store_uuid`
  - backfills `store_uuid` from product ownership for product-backed order items
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderItem.php`
  - adds explicit `created_by_user_uuid` and `store_uuid` semantics
  - keeps `vendor` relation as compatibility alias over creator audit
  - adds `store` relation
  - vendor actor scoping now resolves through store ownership
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Order/Item/OrderItemCreateData.php`
  - create path now persists both authority snapshot and creator audit
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Order/Item/OrderItemData.php`
  - response contract now exposes both `vendor_uuid` audit and `store_uuid` authority
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/Order.php`
  - vendor order visibility is now store-scoped at the query layer
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Policies/OrderPolicy.php`
  - vendor order authorization now checks for store-authorized items
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderController.php`
  - vendor order show now returns only the requesting vendor’s store-authorized items while super-admin still sees the full order
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
  - added focused coverage for:
    - vendor index visibility on mixed-store orders
    - vendor show item filtering
    - super-admin full-order visibility

## Vendor Changes
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/page.tsx`
  - products page now reads `createdBy.name`
  - product list payload key corrected to `products`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/index.d.ts`
  - product types now include `createdBy`, `updatedBy`, and audit field UUIDs
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/schemas/ProductSchema.ts`
  - product response parsing now matches the new audit-field contract
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/schemas/orderSchema.ts`
  - order-item contract now accepts `created_by_user_uuid`, `store_uuid`, and optional `store` summary alongside the existing `vendor` relation

## Notes
- product authority and order-item authority are now aligned on the same store-scoped business boundary
- `vendor_uuid` remains a compatibility/output alias for creator audit, not the authority root
