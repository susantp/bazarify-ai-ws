# Mobile Structural Auth Ownership Completion

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app` (mobile only)

## Problem
Mobile auth ownership was partially structural (root `(app)` vs `(guest)` split), but non-root layers still executed auth-domain redirects (`router.replace`) during unauthorized and logout paths.

This kept duplicate navigation authority and could still trigger post-mount correction behavior.

## Root Cause
Auth-domain navigation logic existed outside root navigator ownership:
- API client unauthorized handling redirected to guest route directly.
- Logout flow redirected to guest route directly.
- Legacy `AuthGuard` still had redirect capability.

Because these ran outside root tree selection, navigation correctness remained partly imperative instead of purely structural.

## Changes Applied
1. Removed auth-domain navigation from unauthorized API flow:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- No `router.replace` on missing token/401.
- Unauthorized now clears auth session state only.

2. Centralized unauthorized session clearing to include atom state mutation:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`
- Added `clearAuthState()` and `clearAuthSession()`.
- `clearAuthSession()` clears storage + sets:
  - `tokenAtom = null`
  - `userAtom = null`
  - `authStatusAtom = "guest"`

3. Removed logout redirect correction:
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- Logout now only clears storage and auth atoms.

4. Retired guard redirect authority:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Guard is now inert wrapper (no redirect behavior).

## Behavioral Result
Auth-domain transitions now depend on auth state mutation and root tree remounting only.
Non-root layers no longer normalize auth by `router.replace`.

## Remaining Intent Routing
Feature CTAs still route by user intent (`guest -> login`, `authenticated -> protected`), but no longer depend on guard/axios/logout correction redirects.
