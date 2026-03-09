# Problem Statement
Verify the bounded architecture shift from a practical `public + guest + private` route model toward a `public + private` capability model with auth-entry screens mounted inside the public shell.

## Confirmed Facts
- Public shell now owns auth-entry routes through:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/login.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/register.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/request-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/verify-password-reset.tsx`
- Authenticated root mounts:
  - `/(public)`
  - `/(private)/(tabs)`
- Guest root mounts:
  - `/(public)`
  and no longer mounts `/(guest)` as a primary capability tree.
- Public auth-entry screens redirect away when authenticated via:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/PublicAuthEntryBoundary.tsx`

## Assumptions
- Legacy `app/(guest)/**` files are now compatibility wrappers or dormant route definitions, not the primary navigation contract.

## Verification Results
- Stale guest auth route search found no remaining live navigation callers to old guest login/register/reset paths. The only remaining `guestAccountIndex` reference is in `/Users/apache/techbizz/bazzarify-app/app/(guest)/_layout.tsx`, which is now legacy route definition only.
- Targeted TypeScript filtering for all architecture-shift files returned no matches:
  - `bunx tsc --noEmit 2>&1 | rg 'app/\\(public\\)/_layout.tsx|app/\\(public\\)/auth/login.tsx|app/\\(public\\)/auth/register.tsx|app/\\(public\\)/auth/request-password-reset.tsx|app/\\(public\\)/auth/verify-password-reset.tsx|modules/auth/components/PublicAuthEntryBoundary.tsx|modules/auth/screens/LoginScreen.tsx|modules/auth/screens/RegisterScreen.tsx|modules/auth/screens/RequestPasswordResetScreen.tsx|modules/auth/screens/VerifyPasswordResetScreen.tsx|modules/auth/screens/GuestAccountLandingScreen.tsx|modules/core/providers/coreProviders.tsx|modules/core/utils/protectedNavigation.ts|components/account/LoginFormHelperText.tsx|app/\\(guest\\)/register.tsx|app/\\(guest\\)/request-password-reset.tsx|app/\\(guest\\)/verify-password-reset.tsx' || true`
  - Result: no matches
- File review confirms protected intent still lands in login through `/auth/login` and authenticated users are redirected away from public auth-entry routes.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/login.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/request-password-reset.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/verify-password-reset.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/PublicAuthEntryBoundary.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/RegisterScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/RequestPasswordResetScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/VerifyPasswordResetScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/protectedNavigation.ts`

## Side Effects
- Auth-entry screens remain reachable for guest users without requiring a separate guest capability tree.
- Existing guest route files remain in the repo, but they are no longer the primary route ownership path.

## Verification Steps
- Completed route literal audit.
- Completed targeted type-check filtering.
- Completed final file review for root/public/private ownership.
