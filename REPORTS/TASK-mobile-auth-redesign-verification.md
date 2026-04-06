# Mobile Auth Redesign Verification

## Verification Matrix
- Cold start with valid persisted session:
  - expected: session restores to `authenticated` before private capability renders; no full bootstrap fan-out required
  - evidence: `sessionController.test.ts` covers persisted session restore into runtime auth state
- Cold start with no session or expired token:
  - expected: session resolves to `guest`; invalid persisted auth data is cleared
  - evidence: `token.test.ts` covers token expiry cleanup and malformed stored user cleanup
- Login or registration success:
  - expected: auth action dispatches session success only; post-login redirect and success toast come from centralized session handling
  - evidence: login/register code paths now call session controller only; `sessionController.test.ts` covers `login_succeeded` event emission
- Logout:
  - expected: session moves through `logging_out` to `guest`, clears auth-dependent runtime state, and leaves navigation correction to the root resolver
  - evidence: `sessionController.test.ts` covers logout completion event and guest state result
- 401 / forced reauth:
  - expected: redirect intent can be stashed, persisted auth is cleared, session moves to `reauth_required`, and the root resolver controls domain correction
  - evidence: `sessionController.test.ts` covers `reauth_required`; `axios.ts` now routes 401 handling into the session controller
- Auth-entry access while already authenticated:
  - expected: centralized route coordinator redirects away from auth-entry routes
  - evidence: shared route policy plus resolver rewrite; `routePolicy.test.ts` covers auth-entry classification
- Guest access to private routes:
  - expected: shared route policy classifies private targets consistently, redirect intent stores only protected targets, and guest resolver correction uses the same classification source
  - evidence: `authRedirect.test.ts` and `routePolicy.test.ts`
- Resume from background:
  - expected: persisted session is re-synced without rerunning full cold boot; authenticated data refresh runs separately
  - evidence: session bootstrap and session effects hooks split restore from authenticated hydration

## Automated Checks
- Passed:
  - `bun test /Users/apache/techbizz/bazzarify-app/modules/auth/__tests__/token.test.ts`
  - `bun test /Users/apache/techbizz/bazzarify-app/modules/core/__tests__/authRedirect.test.ts /Users/apache/techbizz/bazzarify-app/modules/auth/__tests__/routePolicy.test.ts /Users/apache/techbizz/bazzarify-app/modules/auth/session/__tests__/sessionController.test.ts`
- IDE diagnostics:
  - `ReadLints` reported no errors in the touched auth/core files after the refactor

## Known Verification Limitation
- `npm --prefix "/Users/apache/techbizz/bazzarify-app" run lint` did not complete because the repository's ESLint setup currently crashes in an unrelated file with:
  - rule load failure: `react/display-name`
  - file surfaced by the crash: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/message/activities.tsx`
- This blocked a full repo lint pass, but it is not introduced by the auth redesign files.

## Residual Manual Checks Recommended
- Manual cold-start verification on device/emulator for:
  - login success with no loader hang
  - logout from a private route
  - expired session while on a private screen
  - resume after backgrounding while authenticated
