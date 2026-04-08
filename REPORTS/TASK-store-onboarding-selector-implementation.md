# Task Implementation

## Title
Store-onboarding category selector redesign

## Changes Applied
- Removed the eager sellable-category fetch from `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/settings/store-onboarding/page.tsx`.
- Added a paginated sellable-category search action in `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`.
- Added a lightweight onboarding category option type in `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/schemas/storeOnboarding.ts`.
- Refactored `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx` to:
  - keep selected categories as draft objects
  - fetch search results on demand
  - support search-result pagination
  - keep selected categories visible and removable independently of the current search page

## Implementation Notes
- Initial page load now only depends on onboarding store types and their existing onboarding category sets.
- Search results are fetched only when the picker is open and the user has entered a search query.
- The current save flow still submits category UUIDs to the existing onboarding update endpoint.
- Bulk preview and bulk apply remain unchanged.
