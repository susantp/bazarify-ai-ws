# Task Report

## Title
Store onboarding rollout chunk 7 explicit bulk apply tool

## Phase
Plan

## Solution Strategy
Implement Chunk 7 as a bounded backend-first bulk apply workflow that reuses existing store-category authority and ships only additive semantics in its first version.

## Planned Steps
1. Add a backend application path that:
   - resolves the active onboarding set for a store type
   - selects matching existing stores
   - computes missing categories per store
   - applies only missing categories into `store_categories`
2. Add admin-safe preview metadata:
   - target store count
   - stores already up to date
   - categories to be added
3. Add an admin trigger surface in vendor UI near onboarding management, not in a separate unrelated screen.
4. Keep the first version scoped to:
   - selected store type
   - explicit apply action
   - additive sync only
5. Defer destructive reconciliation and removal semantics to a later dedicated task if ever needed.

## Verification Plan
- backend tests for:
  - additive-only behavior
  - no-store-type / no-active-set failure cases
  - no duplicate category assignments
- vendor runtime verification for:
  - preview visibility
  - explicit confirmation action
  - result feedback

## Constraints
- Do not mutate existing stores automatically on onboarding-set edit.
- Do not remove categories from stores in this slice.
- Keep the bulk action clearly explicit, previewed, and admin-only.
