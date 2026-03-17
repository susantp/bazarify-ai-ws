# Order Authority UX Plan

## Backend
- restrict whole-order status mutation to `super-admin`
- expose vendor-visible item counts on the order index payload using the same store-authority boundary as the order query
- keep mixed-store order visibility test coverage aligned with the new payload fields

## Vendor
- resolve current actor from session on order list/detail routes
- fetch status options only when the actor can manage whole-order status
- make vendor list/detail labels, counts, and totals scoped to visible store items
- preserve full-order controls and totals for `super-admin`

## Verification
- focused backend tests:
  - `OrderStoreAuthorityTest`
  - `OrderStatusHistoryTest`
- vendor:
  - `bunx tsc --noEmit`
  - targeted ESLint on touched order files
