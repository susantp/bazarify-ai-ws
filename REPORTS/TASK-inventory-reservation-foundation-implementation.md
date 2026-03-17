# Inventory Reservation Foundation Implementation

## Backend
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Enums/InventoryReservationState.php`
  - added explicit reservation states:
    - `pending`
    - `reserved`
    - `partially_consumed`
    - `consumed`
    - `partially_released`
    - `released`
    - `expired`
  - state enum now explicitly answers whether a reservation still holds inventory
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/InventoryReservation.php`
  - added canonical reservation model
  - includes:
    - `variant_uuid`
    - `order_uuid`
    - `order_item_uuid`
    - `quantity`
    - `state`
    - reservation/consume/release timestamps
  - includes `active()` scope based on state semantics
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_03_18_220000_create_inventory_reservations_table.php`
  - created the reservation table and indexes
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
  - added reservation relation
  - added canonical inventory calculations:
    - `activeReservedQuantity()`
    - `availableToSellQuantity()`

## Design Boundary
- this chunk does not yet reserve inventory during checkout/order creation
- it creates the canonical reservation source of truth and the variant-side availability semantics needed for later chunks
