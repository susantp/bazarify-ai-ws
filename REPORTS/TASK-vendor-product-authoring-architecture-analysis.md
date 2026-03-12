# Task Analysis

## Title
Vendor product authoring architecture cleanup

## Problem Statement
Vendor product create and update flows still work, but their implementation remains harder to reason about than it should be. Category selection, specification state, variant drafting, image handling, payload serialization, API submission, and toast behavior are still coordinated across large hooks and broad return surfaces. This increases the risk of fragile changes, duplicated logic, and UX regressions as the product-authoring flow continues to evolve.

## Confirmed Facts
- Create and update still expose large orchestration hooks:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- The shared helper in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts` improved submission preparation, but orchestration is still spread across hook-local state, `useCategory`, `useVariant`, and edit-hydration helpers.
- Category changes remain behaviorally significant:
  - category selection loads specifications and attributes
  - specification state resets on category change
  - variant selections reset or are rehydrated based on category attributes
- Variant drafting remains string-key based:
  - draft identity uses `createVariantDraftKey(...)`
  - `useVariant.ts`, `VariantGrid.tsx`, and `editProductUtils.ts` all coordinate against that key shape
- Submission feedback is still mostly terminal-toast oriented:
  - `prepareProductSubmission(...)` returns one message string
  - create/update hooks toast that summary rather than returning section-local feedback to the UI
- UI composition in create/edit remains heavily coupled to hook return shape:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
- Backend authority remains structurally correct:
  - product update still derives persistent ownership from the existing product
  - category sync and variant ownership validation remain server-side in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`

## Recurring Risks
- Create and update can drift because they still assemble authoring behavior through different local paths.
- Category-driven behavior is easy to break because form state and variant state are linked implicitly rather than through one explicit product-draft model.
- Validation and authoring errors are hard to present well because the current flow collapses many failure modes into a single toast summary.
- Large hook return objects make it too easy for UI composition to depend on internal orchestration details.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/editProductUtils.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/ProductVariant.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`

## Root Cause Analysis
- The product-authoring flow behaves like a state machine, but the codebase does not yet model it explicitly.
- Hook boundaries are based more on local concerns (`useCategory`, `useVariant`, `useProduct`) than on authoring workflow boundaries.
- Shared helpers reduced duplication, but they did not yet create a single typed domain model for:
  - draft state
  - category-context changes
  - edit hydration
  - submission preparation
  - validation feedback
- UI components are still asked to coordinate behavior through many low-level handlers instead of consuming a narrower authoring controller surface.

## Directional Conclusion
The next step should not be more piecemeal fixes. The right move is a bounded authoring-architecture refactor that introduces a clearer product-authoring controller/draft boundary, keeps backend ownership and validation authoritative, and narrows how create/edit UIs interact with authoring state.

## Solution Direction
- Introduce a clearer typed authoring model that separates:
  - basic product fields
  - category context
  - specifications
  - variant draft state
  - submission state
- Unify create and update around one authoring orchestration layer instead of parallel hook logic.
- Keep framework-specific concerns at the edges:
  - API actions
  - router navigation
  - toast display
- Prefer returning structured feedback from submission preparation so the UI can evolve toward section-local validation instead of one terminal toast.
- Preserve existing backend authority; do not move product, category, or variant ownership logic into vendor code.

## Side Effects To Evaluate In Planning
- Edit hydration must remain compatible with existing server payloads.
- Variant image removal must remain safe for existing images and new uploads.
- Category changes must intentionally reset or preserve draft state according to explicit rules, not accidental state leakage.
- Runtime verification must include the vendor app via `bun dev --port 3001`.
