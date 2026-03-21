# Category Creation Rollout Plan

## Goal
Add a real category creation flow aligned with the post-sellability category model.

## Slice
Single bounded slice across backend, vendor, and brain.

## Backend Changes
1. Add `store()` to `CategoryController`.
2. Restrict create to admin actors.
3. Validate:
   - `name` required string
   - `parent_uuid` optional existing category uuid
   - `attributes` optional string array
   - `specifications` optional string array
4. Derive legacy-tree fields server-side:
   - `parent_id`
   - `id`
   - `position`
   - `slug`
5. Return the created category payload with parent/children context.
6. Add focused backend feature coverage.

## Vendor Changes
1. Add category create route config and action.
2. Add a real `/categories/create` page.
3. Fetch categories, attributes, and specifications on the server for bootstrap.
4. Build a client form with:
   - name
   - optional parent category selector
   - attributes multiselect
   - specifications multiselect
   - sellability hint derived from attributes
   - field-keyed validation rendering
5. Add create CTA on the categories index for admin only.

## Verification
- Backend focused category creation test.
- Vendor `bunx tsc --noEmit`.
- Targeted vendor ESLint on touched files.
- Confirm repo state remains cleanly sliceable for commit.
