# Inventory Reservation Fulfillment Reconciliation Implementation

## Backend
- `Modules/OrderManagement/app/Services/Order/ItemFulfillmentUpdater.php`
  - now runs item mutation, reservation reconciliation, and order status projection in one transaction
  - consumes or releases active reservations linked to the order item

## Tests
- `OrderItemFulfillmentTest.php`
  - now asserts ship flow consumes only the acting vendor item reservation
- `OrderItemReservationReconciliationTest.php`
  - covers cancel flow releasing the linked reservation
