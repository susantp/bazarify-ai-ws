# Problem Statement
Implement a bounded mobile fix that resolves guest account-tab back behavior and removes naive bootstrap auth-task sequencing.

## Confirmed Facts
- Shared guest account UI is needed to avoid duplicating the landing screen.
- Bootstrap currently resolves token first but does not use that resolved token as the single source of truth for later hydrations.

## Assumptions
- The existing guest account landing route should remain available, but the public account tab should stop targeting it directly.

## Root Cause Analysis
The existing implementation mixes route ownership and auth-context ownership in ways that create back-stack loops and brittle startup behavior.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/cartTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/createAddressesTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/utils/hydrateCart.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/hydrateAddresses.ts`

## Solution Strategy
- Extract shared guest account landing UI.
- Re-own guest account tab under the public account route.
- Gate bootstrap authenticated hydration on a single resolved token and clear guest atoms when absent.

## Side Effects
- Guest account entry remains available from the guest stack but is no longer the tab’s primary destination.
- Bootstrap behavior becomes more explicit and less storage-driven.

## Verification Steps
- Re-open all changed files after edit.
- Run targeted type-check filtering for changed files.
