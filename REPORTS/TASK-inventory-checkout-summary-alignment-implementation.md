# Inventory Checkout Summary Alignment Implementation

## App
- Added shared cart inventory summary helper:
  - `modules/cart/utils/getCartInventoryState.ts`
- Checkout order details now show:
  - blocking out-of-stock warning
  - low-stock warning
  - per-line stock state
- Checkout bottom CTA now supports disabled state and helper text.
- Checkout hook blocks payment navigation when unavailable items exist.
- Payment flow now rechecks the same cart inventory state before COD placement and shows a blocking banner on the payment screen.

## Boundary
- No backend or consumer proxy change was required in this slice.
- The app intentionally reuses the backend-derived cart item inventory snapshot added in the previous slice.
