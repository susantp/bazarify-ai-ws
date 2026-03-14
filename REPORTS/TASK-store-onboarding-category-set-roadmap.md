# Task Plan

## Title
Store onboarding category set roadmap

## Objective
Break the onboarding-category rollout into implementation slices that can be completed, verified, and committed independently while preserving the locked design decisions.

## Chunk 1: Domain Foundation
Status: Completed

Scope:
- introduce store types as DB-backed authority for onboarding assignment
- introduce onboarding default category-set authority scoped by store type
- seed initial generic store types for bootstrap only

Deliverables:
- backend schema/model/service foundation
- admin-safe source-of-truth for active set per store type
- migration/seed path for initial setup

Verification:
- backend migration/tests
- no effect on existing store behavior yet

## Chunk 2: Store Creation Assignment
Status: Completed

Scope:
- require store type during store creation
- preview assigned categories for selected type in vendor UI
- snapshot selected type’s onboarding categories into `store_categories` during store creation

Deliverables:
- updated vendor store creation flow
- synchronous assignment in backend application service
- no temporary empty-category state for new stores

Verification:
- vendor runtime flow
- backend store creation tests

## Chunk 3: Post-Creation UX
Status: Completed

Scope:
- preserve interrupted-flow return intent
- add direct store-creation success state for non-interrupted onboarding
- show assigned categories and CTA to create first product

Deliverables:
- vendor UX transition screen/state
- return-intent behavior remains intact

Verification:
- interrupted flow runtime test
- direct store creation runtime test

Completion Notes:
- interrupted-flow return intent remains structurally preserved
- direct store creation now has a dedicated success route/state
- persona-backed browser verification now covers:
  - no-store guarded product entry
  - store-backed product entry
  - direct store-created success-route access

## Chunk 4: Legacy Remediation And Guarding
Status: Completed

Scope:
- block product authoring for legacy zero-category stores
- route legacy incomplete stores to remediation/completion state instead of store creation
- keep global store/category prerequisite consistent across product-authoring entry points

Deliverables:
- remediation path
- guard updates
- explicit incomplete-setup messaging

Verification:
- no-store user
- zero-category legacy store
- normal assigned store

Completion Notes:
- no-store and zero-category states are now distinct
- zero-category legacy stores no longer enter product authoring or remain on the success route
- ready stores keep the normal product-authoring path

## Chunk 5: Admin Management Surface
Status: Completed

Scope:
- superadmin controls onboarding sets per store type
- one active set per store type
- preview categories in each set
- future-stores-only semantics clearly shown

Deliverables:
- admin management UI
- active-set semantics

Verification:
- admin runtime flow
- no retroactive mutation of existing stores

Completion Notes:
- superadmin now has a dedicated onboarding-set management surface by store type
- admin updates are explicitly future-store-only and do not mutate existing stores
- runtime verification closed both read and save behavior after correcting the backend path and subdomain-parameter handling

## Chunk 6: Admin Visibility And Reusable Grid
Status: Completed

Scope:
- surface store/onboarding status from `/users`
- add filters for users with stores and onboarding state
- extract or complete reusable grid/filter capability without breaking current screens

Deliverables:
- admin visibility into store onboarding status
- reusable data-grid/filter path adopted in this slice

Verification:
- current screens remain functional
- new filters work with existing datasets

Completion Notes:
- `/users` now has store/onboarding visibility instead of a generic identity-only listing
- reusable filtering for the current slice is anchored in core client components instead of another one-off page-only table
- the route rename question is explicitly deferred and not mixed into this visibility slice

## Chunk 7: Explicit Bulk Apply Tool
Status: Completed

Scope:
- explicit admin-triggered bulk apply of onboarding defaults to selected existing stores

Verification:
- live backend preview/apply contract verification
- vendor admin runtime verification
- vendor static verification

Completion Notes:
- explicit bulk apply now exists inside the admin onboarding management surface
- the first release is additive only and preserves existing store-specific assignments
- preview and apply are separated so blast radius is visible before mutation
- backend file-level automated coverage still needs separate bootstrap repair, but live contract verification closed the shipped behavior

## Progress Rule
- Each chunk should become its own governed task with analysis, plan, implementation, verification, cleanup, and commit when repository state allows a clean slice.
- Chunk completion should update this roadmap report by changing the relevant `Status`.

## Current Recommendation
The locked onboarding rollout is now complete through Chunk 7. Any further work should be treated as follow-up tasks, not as part of the initial rollout:
- backend bootstrap repair for the focused bulk-apply test
- deferred `/users` to `consumers` naming cleanup
- deferred sidebar drawer/backdrop UX cleanup
