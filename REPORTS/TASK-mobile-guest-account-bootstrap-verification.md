# Problem Statement
Verify that guest account entry no longer traps users in the account experience and that bootstrap auth hydration now follows one resolved auth context instead of fragmented storage-based checks.

## Confirmed Facts
- Guest account tab now points to `/account` inside the public tabs tree:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- Public account route now renders guest landing content inline for guests and redirects authenticated users to `/account/profile`:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- Shared guest account landing UI is reused by both:
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- Bootstrap now resolves token once and gates authenticated hydration in:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`

## Assumptions
- Keeping guest account entry inside the public tab route allows Android back to follow tab history rather than re-entering the guest stack.

## Verification Results
- Targeted TypeScript filtering for all changed files returned no matches:
  - `bunx tsc --noEmit 2>&1 | rg 'app/\\(public\\)/\\(tabs\\)/account.tsx|app/\\(public\\)/\\(tabs\\)/_layout.tsx|app/\\(guest\\)/guestAccountIndex.tsx|modules/auth/screens/GuestAccountLandingScreen.tsx|modules/core/hooks/useBootstrapApp.ts|modules/auth/boot/cartTask.ts|modules/auth/boot/createAddressesTask.ts|modules/cart/utils/hydrateCart.ts|modules/auth/utils/hydrateAddresses.ts|modules/auth/utils/index.ts|modules/auth/utils/token.ts' || true`
  - Result: no matches
- File review confirms guest bootstrap path:
  - `hydrateToken(...)` runs first
  - when token is absent, user/cart/address atoms are cleared and authenticated hydration tasks are skipped
- File review confirms session-clear path now clears:
  - token
  - user
  - cart
  - selected delivery address
  - address list
  - address draft

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/cartTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/createAddressesTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/utils/hydrateCart.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/hydrateAddresses.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`

## Side Effects
- Guest account landing remains accessible from the guest stack when explicitly routed there, but it is no longer the public account tab’s primary target.
- Guest/resume bootstrap now performs less work and fewer storage-driven auth decisions.

## Verification Steps
- Completed final file inspection for route ownership.
- Completed targeted TypeScript filter for the changed file set.
- Completed bootstrap/session-clear path review.
