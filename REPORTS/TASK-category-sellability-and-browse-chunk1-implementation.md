# Chunk 1 Implementation

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 1: category domain semantics and backend contract foundation

## What Changed
- Category model now infers sellability from attached specifications and/or attributes:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Category.php`
- Product model now has a primary-category semantic alias on top of the existing legacy column:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
- Product category assignment policy now enforces:
  - assigned category must be sellable
  - admin may assign any sellable category
  - vendor may assign:
    - a directly granted category
    - or a broader sellable ancestor when the store currently holds assigned descendants
  - implementation:
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
- Vendor assigned-category tree now expands broader granted nodes into visible descendants instead of assuming only leaf grants matter:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`

## Intent
- Shift backend semantics away from “leaf only” without forcing vendor/app UX changes in the same slice.
- Keep current system behavior compatible while enabling broader sellable-node assignment later.
- Prepare store-category authority to evolve from leaf-shaped grants toward sellable-node grants in a later chunk.

## Notes
- This chunk does not yet redesign vendor category selection UX.
- This chunk does not yet redesign consumer category browse pages.
- Store onboarding/admin grant management is not changed yet; that remains a later alignment chunk.
