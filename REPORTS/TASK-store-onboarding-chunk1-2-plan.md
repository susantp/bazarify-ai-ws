# Task Report

## Title
Store onboarding rollout chunks 1 and 2 plan

## Problem Statement
Implement the first two rollout chunks for typed onboarding category defaults: establish the backend domain foundation, then make store creation select a store type and snapshot onboarding categories into `store_categories`.

## Solution Strategy
1. Add backend store-type and onboarding-default-category-set foundation.
2. Extend store creation validation/data/model flow to require a store type and assign onboarding categories synchronously.
3. Add vendor-side store type loading plus category preview in the existing store setup flow.
4. Update the store-required messaging so it reflects the new immediate-assignment behavior instead of the older admin-only assignment story.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/**`
- `/Users/apache/techbizz/bazarify-ai-ws/MAP/behavior-map.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/**`

## Planned Implementation
- Backend:
  - create `store_types` and onboarding default category set persistence with seeds and relations
  - expose a read endpoint for store-creation UI to fetch available store types with preview categories
  - extend store creation request/data/model/controller flow to require `store_type_uuid`
  - snapshot the active onboarding categories for the selected store type into `store_categories` in the same transaction as store creation
- Vendor:
  - extend the store setup schema/form to include store type selection
  - fetch available store types and preview assigned categories before submission
  - preserve existing return-intent behavior
  - update copy to match the new onboarding rule
- Brain:
  - update behavior map and relevant memory notes after implementation/verification

## Verification Strategy
- Backend:
  - targeted PHP tests around store creation and category assignment
  - containerized backend command path if local PHP is unavailable
- Vendor:
  - `bunx tsc --noEmit`
  - targeted ESLint on touched files
  - runtime verification with `bun dev --port 3001`
- Behavior:
  - new store cannot be created without store type
  - selected store type previews categories
  - created store receives onboarding categories immediately
  - product category fetch sees those categories after store creation

## Documentation Impact
- Update `TASK.md`, task reports, change log, and behavior map.
- If the implementation changes governed expectations around store onboarding/category entitlement, update distilled memory accordingly.

## Cleanup Expectations
- Avoid leaving partial seed/test scaffolding disconnected from runtime code.
- Keep the new domain shape explicit and minimal; do not introduce parallel assignment systems outside `store_categories`.
