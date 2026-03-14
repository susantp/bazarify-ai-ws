# Task Report

## Title
Store onboarding rollout chunk 7 explicit bulk apply tool

## Phase
Analysis

## Problem Statement
The onboarding rollout now supports typed onboarding defaults for future stores and admin visibility into store readiness, but there is still no explicit admin workflow to apply current onboarding defaults to existing stores. That bulk action was intentionally deferred because it can create high-risk side effects if it bypasses the existing store-category authority path.

## Confirmed Facts
- Runtime category authority already exists per store in `store_categories`.
- Existing per-store admin category authority already exists in backend at:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
  - `categories(...)`
  - `syncCategories(...)`
- Current onboarding defaults are admin-managed per store type and are future-store-only by policy.
- Existing stores should not mutate automatically when onboarding defaults change.
- Bulk apply is therefore an explicit admin action, not a background propagation rule.
- The historic backfill command already shows the repo has dealt with store-category seeding before:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Console/BackfillStoreCategoryProductFoundation.php`

## Architectural Reading
- Chunk 7 should reuse the current per-store category assignment authority, not create a competing persistence path.
- The bulk tool should operate as an explicit admin command/action over selected existing stores.
- Because category removal can be dangerous, the first safe version should favor additive sync semantics over destructive replacement.
- Store type should likely be the natural grouping axis because onboarding defaults are already scoped by store type.

## Risks
- Blind bulk replacement can remove categories from stores with live products and create behavioral regressions.
- Applying defaults to stores with existing manual category curation can override intentional admin work.
- Bulk apply without preview/dry-run semantics is too risky for first release.
- If the tool is implemented only in UI without a backend application service, it will be fragile and hard to audit.

## Recommended Direction
- First implementation should be additive bulk apply:
  - apply current onboarding default categories to selected existing stores
  - do not remove categories that are already assigned
- Use store type as the default selection scope.
- Include explicit preview semantics:
  - how many stores will be affected
  - which categories will be added
  - which stores are skipped because they already contain the full set
- Keep destructive reconciliation out of the first slice.
