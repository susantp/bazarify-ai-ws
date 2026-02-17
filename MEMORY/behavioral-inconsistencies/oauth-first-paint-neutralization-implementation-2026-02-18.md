# Implementation Report

## Title
Neutralize router first paint before auth ownership for OAuth callback deep-link return.

## Date
2026-02-18

## Scope
- Mobile only: `/Users/apache/techbizz/bazzarify-app`

## Objective
Prevent Expo Router from mounting guest/app route trees during auth transition windows so callback deep-link path cannot render `+not-found` before resolver-owned navigation completes.

## Changes Implemented

1. Added auth route-hold atom:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authRouteHoldAtom.ts`

2. Gated route-tree mount in core providers while hold is active:
- Resolver remains mounted.
- Guest/app trees are not mounted during hold.
- Neutral loader is rendered instead.
- File: `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`

3. Activated hold during login initiation:
- OAuth login start sets hold true.
- Credentials login start sets hold true.
- Login error paths release hold false.
- Login user-resolution failure path releases hold false.
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`

4. Activated hold for authenticated -> guest auth clears:
- `clearAuthState()` sets hold true only when current status is `authenticated`.
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`

5. Activated hold in explicit logout flow:
- Logout now sets hold true before guest state mutation.
- File: `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`

## Behavioral Ownership Outcome
- First paint during transition now shows neutral loader frame (no route groups mounted).
- Resolver remains the only navigation authority (`router.replace` still only in resolver).
- No callback-path special casing was introduced.
- No OAuth/consumer/resolver route logic was modified.

## Drift Check (Task-Scope)
- Resolver authority preserved (no edit to resolver file).
- No new auth redirects were added outside resolver.
- Route-tree ownership remains structural in root providers; hold only controls mount timing.

## Verification
- Static check run:
  - `bunx tsc --noEmit` (repo has existing unrelated type errors; no new type error introduced by the route-hold files themselves).
- Runtime verification for Google login flicker on Android simulator is pending manual QA.

## Notes
- Existing unrelated working-tree modifications were present before this task and were not altered.
