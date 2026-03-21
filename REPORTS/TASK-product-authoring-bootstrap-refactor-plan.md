# Product Authoring Bootstrap Refactor Plan

Date: 2026-03-22

## Target
- Make product authoring initialization deterministic for both create and edit.

## Implementation Shape
1. Backend
- Add one category authoring-context route/controller that returns:
  - ancestor path
  - sibling collections needed by the dropdown state
  - category specifications
  - category attributes
- Enrich edit payload so the initial edit request already includes the selected leaf category context.

2. Vendor
- Replace promise props on create/edit pages with resolved bootstrap data.
- Remove edit-mount `productPayloadPromise.then(...)` hydration.
- Reuse the single category authoring-context action for leaf-category selection in both create and edit.

3. Verification
- Focused backend tests for:
  - category authoring-context contract
  - edit payload contract
- Vendor checks:
  - `bunx tsc --noEmit`
  - targeted ESLint
  - runtime/product-edit regression pass if environment allows

## Risks
- Product edit payload shape changes require vendor schema updates.
- Category dropdown state must preserve existing root/sub/subchild behavior after the new contract lands.
- Existing user-intended Docker/Xdebug changes in backend must remain untouched.
