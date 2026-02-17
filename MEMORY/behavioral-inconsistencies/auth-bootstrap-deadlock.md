# Auth Bootstrap Deadlock

Date: 2026-02-17
Repo: `/Users/apache/techbizz/bazzarify-app`

## Scope
Diagnostic only. No logic fix applied.

## Instrumentation Added
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
  - `BOOTSTRAP_START`, `BOOTSTRAP_READY`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts`
  - `TOKEN_TASK_START`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`
  - `TOKEN_READ_RESULT`, `AUTH_STATUS_SET(value)`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
  - `APP_LAYOUT_RENDER <authStatus>`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `CORE_PROVIDERS_RENDER { authStatus, ready }`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
  - `RESOLVER_RENDER { authStatus, pathname, isNavReady }`
- `authStatusAtom` setter usage logs (`AUTH_STATUS_SET(...)`) in:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/guest/register.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`

## Android Execution Trace (single run)
Command: `bun run android`

Observed chronological logs:
1. Metro bundle completes for Android.
2. `APP_LAYOUT_RENDER unknown`
3. `APP_LAYOUT_RENDER unknown` (second render)
4. No `BOOTSTRAP_START`
5. No `TOKEN_TASK_START`
6. No `TOKEN_READ_RESULT`
7. No `AUTH_STATUS_SET(...)` from bootstrap path
8. No `CORE_PROVIDERS_RENDER`
9. No `RESOLVER_RENDER`

Reload (`r`) reproduces the same sequence:
- `APP_LAYOUT_RENDER unknown` x2
- still no bootstrap/provider/resolver logs.

## Diagnosis Against Hypotheses
- A) bootstrap never runs: **Confirmed** for this run.
- B) bootstrap runs but does not update state: **Not observed** (bootstrap never starts).
- C) resolver overwrites state back to unknown: **Not observed** (resolver never renders).
- D) storage read never resolves: **Not observed** (token task never starts).

## Root Cause (structural)
Deadlock in mount gating:
- `AppLayout` returns `null` while `authStatus === "unknown"`.
- `CoreProviders` (which mounts `useBootstrapApp`) is only rendered after `authStatus !== "unknown"`.
- `useBootstrapApp` is therefore blocked from running the token hydration that would set auth status out of `unknown`.

Cycle:
`authStatus unknown -> AppLayout returns null -> CoreProviders not mounted -> useBootstrapApp not executed -> authStatus remains unknown`

## Conclusion
The blank screen/unknown stall is caused by bootstrap mount deadlock, not resolver interference.
