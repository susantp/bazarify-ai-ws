# Task Plan

## Title
Store-onboarding category selector redesign

## Planned Changes
1. Remove eager sellable-category loading from the store-onboarding page.
2. Add a vendor action that searches sellable categories with:
   - `filter[sellable]=true`
   - `filter[name]=<search>`
   - `perPage=20`
   - `page`
3. Narrow the onboarding component contract to accept only store types on initial render.
4. Refactor the onboarding component so:
   - selected categories are stored as full draft objects
   - search results are loaded on demand and paginated
   - selected categories remain visible even when not in the current search result page
5. Verify with vendor type-check and production build, then commit workspace and vendor slices separately.

## Constraints
- No backend endpoint changes for the first pass.
- No auth/session behavior changes.
- The route remains dynamic because it reads cookies through authenticated server actions.
