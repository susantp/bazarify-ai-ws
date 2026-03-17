# Item-Scoped Vendor Order Processing Implementation

## Backend
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Enums/OrderItemFulfillmentAction.php`
  - added the minimal action enum:
    - `ship_remaining`
    - `cancel_remaining`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Requests/UpdateOrderItemFulfillmentRequest.php`
  - authorizes item mutation by:
    - matching `order` and `item`
    - `super-admin` access
    - vendor store ownership of the targeted item
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/ItemFulfillmentUpdater.php`
  - mutates remaining item quantity
  - projects aggregate order status from item fulfillment totals
  - records order status history when the aggregate status changes
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderItemFulfillmentController.php`
  - exposes the new mutation endpoint
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/routes/api.php`
  - added `orders/{order}/items/{item}/fulfillment`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderItemFulfillmentTest.php`
  - covers vendor-owned item shipping and cross-store forbiddance

## Vendor
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/actions/actionUpdateOrderItemFulfillment.ts`
  - added server action for the new backend endpoint
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/routes/order.ts`
  - added item-fulfillment route config
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/order/Show.tsx`
  - vendor-only item action buttons now render per visible item:
    - `Ship Remaining`
    - `Cancel Remaining`
  - actions refresh the order detail after mutation

## Implementation Boundary
- this is intentionally the first item-scoped processing slice
- it does not yet introduce a full vendor fulfillment state machine, tracking numbers, or per-item history UI
