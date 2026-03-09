# Problem Statement
The mobile app should behave more like a public shell with auth-entry interruptions than a hard guest-domain replacement flow. Right now, the guest account landing still enters login/register with `replace`, which causes Android back to exit the app instead of returning the user to the public shell.

## Confirmed Facts
- Guest account landing currently uses:
  - `router.replace("/(guest)/login")`
  - `router.replace("/(guest)/register")`
  in `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- Login screen uses push to register:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx`
- Forgot-password helper still points at a legacy path:
  - `router.push("/(tabs)/guest/request-password-reset")`
  in `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- Password reset completion currently replaces to login:
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

## Assumptions
- The intended target is not to remove the guest route group entirely in one pass.
- A bounded implementation can keep the guest group as auth-entry flow while making it behave like a forward navigation interruption from the public shell.

## Root Cause Analysis
The main UX problem is navigation semantics, not route existence:
- `replace` is being used where users expect `push`
- this discards the prior public-shell history entry
- Android back from login/register therefore exits instead of returning to account landing or prior browsing

There is also one stale route literal that still points at an old path contract.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

## Solution Strategy
1. Change guest account landing login/register actions from `replace` to `push`.
2. Normalize any remaining legacy guest-auth route literals.
3. Keep terminal auth-flow transitions (`post reset -> login`) explicit, but verify they use current canonical guest paths.

## Side Effects
- Back from login/register should now return to the public account landing or prior public screen instead of exiting.
- The guest auth flow remains structurally separate but operationally behaves like an auth-entry overlay from the user’s perspective.

## Verification Steps
- Confirm guest account landing uses push for login/register.
- Confirm forgot-password helper uses canonical current guest route.
- Run targeted TypeScript filtering for changed files.
