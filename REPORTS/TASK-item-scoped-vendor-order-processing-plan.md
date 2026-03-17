# Item-Scoped Vendor Order Processing Plan

## Backend
- add a dedicated item-fulfillment endpoint under the order resource
- authorize by item/store ownership for vendors and allow `super-admin`
- support a minimal first action set:
  - `ship_remaining`
  - `cancel_remaining`
- project aggregate order status from item quantities after each item mutation

## Vendor
- add a server action for the new item-fulfillment endpoint
- expose vendor-only item action buttons on the order detail surface
- keep super-admin whole-order status controls separate

## Verification
- focused backend tests:
  - new item-fulfillment test
  - existing vendor order store scoping test
  - existing order status-history authorization test
- vendor:
  - `bunx tsc --noEmit`
  - targeted ESLint on touched order files
