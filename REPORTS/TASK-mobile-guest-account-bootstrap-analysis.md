# Problem Statement
Guest users can get trapped in the account experience because the public account tab sends them into the guest stack instead of keeping them inside the public tab domain. Separately, the mobile bootstrap pipeline is structured naively: auth context is resolved once, but follow-up bootstrap tasks still independently re-read storage and infer auth capability for themselves.

## Confirmed Facts
- Public account route currently redirects guests to `/guestAccountIndex`:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- Public tabs currently target `/guestAccountIndex` for guest account entry:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/guestAccountIndex` lives in the guest stack, not in the public tabs tree:
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/_layout.tsx`
- Bootstrap currently runs, in order:
  - token task
  - user task
  - cart task
  - addresses task
  - splash task
  from `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `hydrateCart()` and `hydrateAddresses()` each call `getAuthToken()` internally instead of receiving the already-resolved auth context.
- `hydrateUser()` reads persisted user storage directly and can therefore populate user state even when there is no valid token unless earlier cleanup already removed `USER_KEY`.

## Assumptions
- The guest account landing content should remain available, but for guest account-tab entry it should render inside the public account tab route rather than pushing into the guest stack.
- Bootstrap should resolve auth once, then conditionally run authenticated hydration based on that resolved token.

## Root Cause Analysis
There are two separate but related ownership problems:

1. Guest account tab ownership leak
- The public account tab exits the tab domain and enters the guest stack for guests.
- Android back then returns to the tab navigator with account still selected, which immediately resolves back to the guest account landing.
- The result feels like being trapped on the account surface.

2. Bootstrap auth-context fragmentation
- Token resolution happens first, but subsequent tasks do not trust that result and instead read storage again.
- Guest bootstrap is therefore not modeled as one resolved state; each task decides independently.
- This allows stale storage-driven state hydration and makes authenticated startup behavior harder to reason about and verify.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/userTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/cartTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/createAddressesTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/utils/hydrateCart.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/hydrateAddresses.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`

## Solution Strategy
1. Render guest account landing inside the public account tab route.
2. Keep authenticated account tab destination on the private profile route.
3. Extract shared guest account landing UI so both the guest stack route and the public account tab can use the same screen content without duplication.
4. Refactor bootstrap to resolve token once, set auth state once, and only run authenticated hydrations when a token is present.
5. When no token is present, explicitly clear user/cart/address atoms instead of letting storage-derived tasks infer guest state ad hoc.

## Side Effects
- Guest account tab back behavior should now follow public-tab history instead of jumping back into the guest stack.
- Guest stack route `/guestAccountIndex` remains available for explicit guest auth flows, but it stops being the primary account-tab target.
- Bootstrap will perform fewer storage reads and will become easier to reason about during resume.

## Verification Steps
- Confirm public account tab points to `/account` for guests and to `/account/profile` for authenticated users.
- Confirm `/account` renders guest landing content inline for guests.
- Confirm bootstrap only runs cart/address authenticated hydration when token is present.
- Confirm guest bootstrap explicitly clears user/cart/address atoms.
