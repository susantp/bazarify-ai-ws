# Inventory Cart And Checkout Availability Implementation

## Backend
- added `InventoryAvailabilityGuard` for reusable variant availability checks
- `Cart` now exposes `quantityFor()` so add and increment can compute target line quantity consistently
- `AddLineItemController` and `IncrementLineItemController` now precheck target quantity before mutating the cart
- `PlaceController` now normalizes inventory validation failures into the existing API response envelope

## Consumer App Contract
- no app-side policy duplication was added
- the existing consumer Next proxy can now forward normalized inventory errors because the backend returns `metaData.error` / `metaData.errorCode`
