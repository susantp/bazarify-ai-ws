# Task Implementation

## Title
React Native navigation stabilization around auth and search

## Changes Applied
- Stabilized public account navigation in `/Users/apache/techbizz/bazzarify-app` by:
  - extracting shared authenticated account rendering into `modules/account/screens/AccountProfileScreen.tsx`
  - reusing that screen from both `app/(private)/(tabs)/account/profile.tsx` and `app/(public)/(tabs)/account.tsx`
  - changing the public tab account entry to always target `/account`
- Removed stale duplicate guest auth structure:
  - deleted `app/(guest)/`
  - removed `modules/auth/components/PublicAuthEntryBoundary.tsx`
  - changed public auth pages under `app/(public)/auth/` to export the canonical auth screens directly
- Stabilized search navigation and state:
  - changed `components/common/NormalTopBar.tsx` to use a controlled `searchValue`
  - synchronized `hooks/useSearchBarHook.ts` with route-param changes
  - changed search history activation to `replace` instead of `push`
  - added `activeSearchQueryAtom` and reset search filters when the active query changes
  - synced `CustomFilterComponent` local state with the stored global filter state so query resets propagate into the sheet UI
- Reduced noisy navigation/auth logging by removing unconditional `console.log` calls from root auth/bootstrap/search surfaces
- Updated `modules/core/utils/axios.ts` so redirect-intent stashing ignores canonical public auth-entry routes instead of the removed `/(guest)` paths

## Implementation Notes
- Kept the root auth tree split and `AuthTransitionResolver` as the transition authority.
- Did not broaden the slice into a full route-taxonomy redesign; protected redirects and product-detail pushes were preserved.
- Chose the “single mutable search workspace” behavior:
  - new searches replace the current search route
  - history-chip activation also replaces the current search route
  - query changes clear prior filter state by default
