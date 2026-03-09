# Problem Statement
Verify that mobile auth-entry flow now behaves like a forward navigation interruption from the public shell rather than a destructive replacement.

## Confirmed Facts
- Guest account landing now uses:
  - `router.push("/(guest)/login")`
  - `router.push("/(guest)/register")`
  in `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- Forgot-password helper now uses the canonical current guest route:
  - `router.push("/(guest)/request-password-reset")`
  in `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- The only remaining `replace("/(guest)/login")` is the terminal password-reset completion in `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`.

## Assumptions
- Keeping `replace` for the terminal password-reset completion is correct because that flow should collapse to login once complete.

## Verification Results
- Re-read the changed files after edit and confirmed auth-entry from guest account landing now preserves back history.
- Targeted TypeScript filtering for the changed file set returned no matches:
  - `bunx tsc --noEmit 2>&1 | rg 'modules/auth/screens/GuestAccountLandingScreen.tsx|components/account/LoginFormHelperText.tsx|app/\\(guest\\)/verify-password-reset.tsx' || true`
  - Result: no matches
- Searched for stale auth-entry route literals and destructive login/register entry:
  - no remaining legacy `/(tabs)/guest/...` literal
  - no remaining `router.replace("/(guest)/login")` or `router.replace("/(guest)/register")` outside the terminal reset-completion path

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

## Side Effects
- Android back from login/register should now return to the previous public-shell screen instead of exiting.

## Verification Steps
- Completed final file inspection.
- Completed targeted type-check filter.
- Completed stale route/search audit for the affected auth-entry paths.
