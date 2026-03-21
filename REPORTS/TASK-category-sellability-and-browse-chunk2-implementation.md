# Chunk 2 Implementation

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 2: vendor product authoring selector redesign

## What Changed
- Vendor product authoring now separates:
  - browsing path
  - committed category
- Category exploration no longer immediately resets specifications and variant configuration.
- Vendors must explicitly commit the currently selected node with `Use this category`.
- The dropdown now surfaces:
  - committed category path
  - current browsing selection
  - whether the selected node is sellable
- Create/edit surfaces now render category-dependent sections based on the committed category rather than on a hardcoded third-level selection count.

## Files
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/index.d.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/CategoryDropdown.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`

## Important Behavior
- Changing the committed category prompts before wiping category-dependent draft state.
- Re-browsing without committing no longer silently resets specifications or variants.
- Submission now uses the committed category, not `selectedCategories.at(2)`.

## Policy Correction
- Sellability is tied to linked attributes only.
- Specifications remain optional metadata and do not create a sellable category on their own.
- That means the category commitment flow remains aligned with the current variant-capable product model rather than introducing a separate specs-only authoring path.
