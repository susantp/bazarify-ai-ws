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

## Discovered Adjacent Blocker
- Categories can now be sellable via linked specifications and/or attributes, but the current product submission contract still assumes variant payloads are always required.
- That means categories that are sellable by specifications only, with no variant attributes, are not fully product-authoring-ready yet.
- This should be treated as the next execution gate before continuing deeper into browse redesign.
