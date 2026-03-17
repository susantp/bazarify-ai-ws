# Inventory Reservation During Order Creation Implementation

## Backend
- `Modules/OrderManagement/app/Services/Order/Creator.php`
  - resolves cart line variant identity
  - locks the variant row with `lockForUpdate()`
  - rejects missing/invalid variant selections
  - rejects oversell using `availableToSellQuantity()`
  - creates `reserved` inventory reservation rows tied to order and order item

## Tests
- updated `CreatorDeliveryDestinationPersistenceTest.php` to use a real variant-backed cart line
- added `CreatorInventoryReservationTest.php` for reservation creation and oversell rejection
