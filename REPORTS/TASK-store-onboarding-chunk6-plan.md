# Task Report

## Title
Store onboarding rollout chunk 6 admin visibility and reusable grid

## Phase
Plan

## Solution Strategy
Implement Chunk 6 as a bounded admin-listing upgrade, not a generalized table-system rewrite.

## Planned Steps
1. Inspect the current backend admin users payload and confirm whether store presence/readiness fields already exist.
2. Move `/users` ownership out of the product-management client component path into an admin/user-oriented module boundary.
3. Strengthen the reusable table path in `modules/core` only as far as needed to support:
   - multi-option filter choices
   - nested status columns
   - current `/users` behaviors without regression
4. Add admin-visible columns for:
   - store presence
   - store readiness / onboarding state
   - optional store type if the payload already carries it cleanly
5. Add filter controls for:
   - users with store / without store
   - ready / remediation / no-store style onboarding states
6. Verify that existing list behavior remains intact while the new filters work on live admin data.

## Verification Plan
- vendor `bunx tsc --noEmit`
- targeted ESLint for the touched admin/user/core table files
- runtime verification on `/users` with seeded admin session
- confirm existing admin listing still renders and filter changes produce expected state transitions

## Constraints
- Do not break current screens that already depend on the shared table/controller path.
- Do not expand this slice into per-store mutation tooling.
- Keep the reusable grid improvements minimal and immediately exercised by `/users`.

## Deferred Adjacent Rename
- The likely `/users` -> `consumers` rename is intentionally deferred into its own later slice so Chunk 6 can focus on visibility and reusable-grid behavior without route/actor renaming churn.
