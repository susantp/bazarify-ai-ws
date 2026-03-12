# Task Plan

## Title
Vendor product authoring architecture cleanup

## Planning Objective
Reshape vendor product create/update authoring into a clearer orchestration model without changing backend ownership rules or introducing a parallel product domain. The refactor should reduce mixed responsibilities, improve type clarity, and prepare the UI for better validation feedback and safer future change.

## Architecture Validation
- The backend remains the authority for product ownership, category authorization, SKU rules, and variant persistence.
- Vendor code may improve orchestration and UX, but it must not absorb backend business authority.
- The refactor should keep framework-specific concerns at the edges:
  - router navigation
  - toast display
  - API actions
- Shared logic should move toward framework-light typed helpers where practical.

## Planned Refactor Shape

### 1. Introduce A Narrow Authoring Controller Surface
- Create a typed authoring controller layer for create/update that owns:
  - basic product draft fields
  - category-context state
  - specification state
  - variant draft state
  - submit eligibility and submit execution
- The create/edit UI should consume a narrower surface instead of many low-level handlers and local implementation details.

### 2. Separate Category Context From Variant Draft Mechanics
- Keep category-context loading in one explicit path.
- Define explicit behavior when category changes:
  - reset specifications
  - reset or rehydrate variant draft state
  - update selectable attributes
- Avoid spreading category-driven resets across multiple hooks.

### 3. Consolidate Variant Draft Semantics
- Preserve the stable draft-key approach already introduced, but move variant-draft transformations behind clearer typed helpers.
- Clarify the difference between:
  - existing persisted variants
  - draft variant rows
  - serialized submission variants
- Reduce string-key and UI-driven assumptions leaking across hooks and utilities.

### 4. Normalize Edit Hydration
- Move edit hydration into one dedicated transformation path that turns backend payload into the authoring draft model.
- Keep existing-image and variant-image identity handling intact.
- Make hydration logic readable enough that category/variant behavior can be verified without tracing multiple hook side effects.

### 5. Improve Submission And Feedback Boundaries
- Keep `prepareProductSubmission(...)` or its successor as the serialization boundary, but return more structured submission feedback.
- The initial implementation does not need full inline validation UI, but it should stop collapsing everything into one opaque string where practical.
- Preserve current UX correctness while making later section-local feedback easier.

### 6. Reduce UI Coupling
- Update create/edit components to depend on the narrower controller contract.
- Keep presentational components presentational:
  - `CategoryDropdown`
  - `ProductVariant`
  - `VariantGrid`
- Push workflow coordination out of UI composition files.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProduct.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/editProductUtils.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/ProductVariant.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`

## Verification Strategy
- Static:
  - `bunx tsc --noEmit`
  - targeted `bunx eslint ...` on changed vendor files
- Runtime:
  - run vendor with `bun dev --port 3001`
  - verify create flow with category selection, specifications, variants, and image upload
  - verify edit flow with existing variants, existing images, and update submission
- Regression focus:
  - category change resets remain intentional
  - variant images remain removable and uploadable
  - edit hydration still maps existing backend payload into the authoring UI correctly

## Side Effects To Watch
- Breaking the relationship between selected category attributes and variant combinations
- Losing persisted variant UUIDs during edit hydration
- Regressing existing image deletion behavior
- Reintroducing create/update drift through inconsistent controller contracts
- Improving internal structure while accidentally degrading runtime UX

## Implementation Order
1. Establish the typed authoring controller and draft contracts.
2. Refactor create flow onto the new controller shape.
3. Refactor update/edit hydration onto the same controller shape.
4. Tighten submission feedback structure.
5. Re-verify static and runtime behavior.
6. Reconcile brain docs only if the architecture meaningfully changes beyond the current direction.
