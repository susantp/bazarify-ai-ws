# Order Authority UX Implementation

## Backend
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Policies/OrderPolicy.php`
  - added `update()` so only `super-admin` can mutate whole-order status
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Requests/UpdateOrderStatusRequest.php`
  - now authorizes against the order policy instead of returning `true`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderController.php`
  - vendor index now returns `visible_items_count` and `visible_item_quantity`
  - counts are derived from the same store-authority scope as vendor order visibility
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStatusHistoryTest.php`
  - update test now reflects `super-admin` authority
  - added vendor-forbidden whole-order update coverage
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
  - now asserts vendor-visible count fields on the list payload

## Vendor
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/orders/page.tsx`
  - resolves session actor and only loads status options for `super-admin`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/orders/[uuid]/page.tsx`
  - resolves session actor and passes whole-order capability into the detail surface
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/order/OrdersServerTable.tsx`
  - vendor table now labels counts as `Your Items`
  - status-action column only renders for `super-admin`
  - vendor copy now describes store-authorized order visibility
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/order/Show.tsx`
  - vendor detail now describes a store-scoped slice
  - vendor totals are derived from visible items instead of reusing platform-wide totals
  - whole-order status update UI only renders for `super-admin`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/hooks/order/useOrderShow.tsx`
  - status options fetch is now conditional on whole-order management capability
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/orderItem/ItemCell.tsx`
  - item detail now shows store context when present
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/schemas/orderSchema.ts`
  - added optional vendor-visible count fields and explicit store summary support
