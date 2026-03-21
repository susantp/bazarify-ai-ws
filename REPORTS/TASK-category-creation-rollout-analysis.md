# Category Creation Rollout Analysis

## Confirmed Facts
- The completed category sellability/browse rollout did not include category creation.
- Backend routing still exposes `POST /product-management/categories` through `Route::apiResource('categories', CategoryController::class)`, but `CategoryController` has no `store()` implementation.
- Vendor category management has no real create surface:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/categories/create/` has no page file.
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/category.ts` has no create action.
- Current vendor category edit is still a placeholder in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/category/Edit.tsx`.
- Current category detail/schema management already encodes the locked sellability rule in copy:
  - attributes make a category sellable
  - specifications alone do not
- Category model semantics remain legacy-id based for tree structure:
  - `categories.parent_id` references legacy numeric `id`
  - roots use `parent_id = 0`
- `Category` now exposes `is_sellable` from attached attributes and should remain the authority for that derived concept.

## Architectural Consequence
- Category management is incomplete if schema editing exists but creation does not.
- After the sellability rollout, creation must not reintroduce old leaf-only assumptions or a parallel sellability flag.
- Creation must preserve the current category-domain rule:
  - sellability derives from attached attributes
  - specifications remain optional metadata

## Scope Decision
- Keep this as one bounded slice:
  - backend `store()` implementation
  - vendor create action + create page + real form
  - inline validation feedback
  - explicit sellability hinting
- Do not expand this slice into:
  - taxonomy redesign
  - image/icon upload for categories
  - category edit completion
  - vendor/admin RBAC overhaul beyond what create itself needs

## Open Design Choice Resolved For This Slice
- Category creation should be admin-owned, not vendor-owned.
- Vendor-facing category browsing can remain, but taxonomy mutation for new category creation should be restricted to admin actors.
