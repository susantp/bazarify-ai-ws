# Inventory Product Card Availability Implementation

## Backend
- `Product` now appends compact inventory summary attributes derived from variants.
- Consumer product list services eager-load minimal variant stock/availability so summary accessors avoid avoidable query churn.
- Search payload verification now asserts projected inventory summary.

## Consumer Proxy
- Product schemas accept the new summary fields for list payload validation.

## Expo App
- Added shared `getProductInventorySummary` helper.
- `ProductCard`, `SingleProductCard`, and `FlashDealsProductCard` now:
  - dim unavailable products
  - show `Out of stock` or `X left` when relevant
  - preserve existing navigation behavior
