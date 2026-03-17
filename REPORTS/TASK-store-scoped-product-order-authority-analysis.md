# Store-Scoped Product And Order Authority Analysis

## Current State
- products currently carry both:
  - `store_uuid` as the newer business authority field
  - `user_uuid` as a legacy owner field still used in persistence and relations
- product policy already leans store-scoped for vendor authority
- order item authority is still vendor-user anchored:
  - `OrderItem::COL_VENDOR_UUID` maps to `user_uuid`
  - order creation resolves vendor authority from product `user_uuid`
  - vendor order visibility in `OrderPolicy` checks item `user_uuid`

## Why This Is Weak
- store is the durable merchant/business boundary
- user is an actor/audit dimension, not the strongest long-term ownership anchor
- keeping `user_uuid` as pseudo-owner makes product/order authority vulnerable to:
  - account changes
  - staff expansion
  - store transfer or multi-user store operation
- order item authority should be snapshotted at order-time from store context, not derived from mutable product-owner user semantics

## What Should Remain
- user identity is still needed for auditability
- we should preserve who created or updated a product/order item where it matters
- audit should be explicit fields, not overloaded ownership fields

## Recommended Model
- `product.store_uuid`
  - canonical business authority
- `product.created_by_user_uuid`
- `product.updated_by_user_uuid`
- `order_item.store_uuid`
  - canonical vendor-processing authority snapshot
- optional explicit order-item audit fields only if required by workflow

## Vendor Order Visibility Direction
- `super-admin`
  - sees full orders globally
- `vendor`
  - sees only orders containing items authorized to the vendor’s store
  - processes only the store-authorized order items, not unrestricted whole-order authority

## Current Code Anchors
- product model:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
- product persistence:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- order creation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
- order item model/data:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderItem.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Order/Item/OrderItemData.php`
- order visibility policy:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Policies/OrderPolicy.php`

## Conclusion
- the system is midway through the ownership transition:
  - products already have store authority available
  - order-item authority still uses vendor-user snapshots
- because the app is not in production, this is the right time to remove pseudo-legacy ownership and move cleanly to store authority plus explicit audit
