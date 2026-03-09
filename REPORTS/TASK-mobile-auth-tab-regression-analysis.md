# Problem Statement
The previous mobile auth-domain cleanup introduced a runtime regression in the public tab layout. Expo Router throws `Cannot use href and tabBarButton together` on the account tab, preventing the guest root from rendering.

## Confirmed Facts
- The failing file is `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`.
- The account tab currently sets both:
  - `href: null`
  - `tabBarButton: (...) => <HapticTab ... />`
- The runtime stack points directly at the public tabs layout during guest-root render.
- The original goal of the prior change was to keep the account tab navigating directly to either:
  - `/account/profile`
  - `/guestAccountIndex`
  without relying on the public `/account` route as the main destination.

## Assumptions
- Expo Router tab configuration treats `href` as mutually exclusive with `tabBarButton`, even when `href` is `null`.
- Returning to a pure `href`-driven tab target will preserve intended behavior while removing the runtime violation.

## Root Cause Analysis
The prior implementation attempted to override tab press behavior with a custom `tabBarButton` while also disabling the route using `href: null`. In Expo Router tabs, those options are mutually exclusive, so the screen fails during layout construction before runtime auth behavior can proceed.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`

## Solution Strategy
- Remove the custom `tabBarButton` override from the account tab.
- Restore a direct `href: accountHref` configuration so the tab still targets the correct guest/private destination without the invalid option combination.
- Re-run a targeted verification pass for the changed file and update governed reports.

## Side Effects
- The account tab will again rely on Expo Router’s normal tab-link behavior rather than a manual `router.navigate` override.
- This fix does not alter the broader protected-route and logout cleanup from the prior task.

## Verification Steps
- Confirm `_layout.tsx` no longer combines `href` and `tabBarButton`.
- Run a targeted TypeScript filter for the changed file.
- Confirm the active task/report trail is updated.
