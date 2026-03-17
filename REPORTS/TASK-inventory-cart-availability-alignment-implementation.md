# Inventory Cart Availability Alignment Implementation

## Backend
- Added `Modules/Consumer/app/Services/CartResponseProjector.php`.
- Cart index and cart mutation controllers now return projected cart payloads instead of raw `Cart::toArray()`.
- Projection resolves variant-backed cart items and appends:
  - `inventory.available_to_sell`
  - `inventory.max_quantity`
  - `inventory.can_increment`

## Consumer Proxy
- Extended `src/modules/order/schemas/orderSchema.ts` so cart items accept the inventory snapshot while preserving the existing proxy role.

## Expo App
- Extended `modules/order/schemas/orderSchema.ts` cart item shape with inventory snapshot.
- `useCartHook` now short-circuits increment attempts when `can_increment` is false and shows a specific stock message.
- `CartItem.tsx` now:
  - disables `+` when max quantity is reached
  - shows compact stock/max hints on the row
- `useCartCardsHook.tsx` now passes the disabled increment state to the row component.
