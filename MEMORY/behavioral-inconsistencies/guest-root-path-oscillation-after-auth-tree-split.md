# Guest Root Path Oscillation After Auth-Tree Split

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app`
Type: Navigation lifecycle diagnosis (no code changes)

## Summary
Guest startup path ownership is split between root default route resolution (`/`) and guest-home targeting in `AuthTransitionResolver` (`/guest/guestAccountIndex`).

After tree flattening to `app/(guest)/*`, resolver still targets a legacy-style guest absolute path contract. This creates a routing ownership mismatch that can produce `/ -> /guestAccountIndex -> /` oscillation behavior when transition navigation executes.

## Evidence Collected

### 1. Route topology (post-split)
Guest files now live under:
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/login.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

There is no root index route file:
- `/Users/apache/techbizz/bazzarify-app/app/index.tsx` does not exist.

There is no guest group index route file:
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/index.tsx` does not exist.

### 2. Guest layout initial screen declaration
`/Users/apache/techbizz/bazzarify-app/app/(guest)/_layout.tsx` declares:
- `Stack.Screen name="guestAccountIndex"`
- then login/register/reset screens.

This means guest stack internal default is `guestAccountIndex`, but root `/` resolution is still separate from explicit index route ownership.

### 3. Resolver contract
`/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx` contains:
- `GUEST_HOME_PATH = "/guest/guestAccountIndex"`

Resolver only navigates on real transitions, not initial `unknown -> guest` mount.

### 4. Android launch trace (captured)
Observed sequence:
1. `APP_LAYOUT_RENDER`
2. `BOOTSTRAP_START`
3. `TOKEN_TASK_START`
4. `TOKEN_READ_RESULT null`
5. `AUTH_STATUS_SET(guest)`
6. `BOOTSTRAP_READY`
7. `CORE_PROVIDERS_RENDER {"authStatus":"guest"}`
8. `RESOLVER_RENDER {"authStatus":"guest","isNavReady":true,"pathname":"/"}`

Repeated render keeps pathname at `/`.
No first-mount resolver replace was observed in this specific startup trace.

## Required Investigation Answers

1. What Expo Router considers initial route for `(guest)` tree
- Guest stack initial route is `guestAccountIndex` (first declared screen in guest layout), but only after group tree is selected.

2. Which index route renders for `/`
- No explicit `app/index.tsx` exists; `/` is root-level default resolution.

3. Multiple layouts/index routes redirecting back to root
- No explicit `Redirect`/`router.replace("/")` owner found in root/guest layouts.

4. Resolver first-mount trigger verification
- Resolver renders on first mount but does not navigate on `unknown -> guest` due to transition guard logic.

5. Route evaluation order
- `bootstrap -> authStatus guest -> providers mount -> resolver render/path read`.

6. Whether `/` belongs to `(guest)` or root navigator
- `/` currently resolves at root-level default route ownership; guest stack routes are mounted beneath selected group.

7. Minimal condition causing second navigation back to `/`
- Any auth transition that executes resolver guest target using stale `"/guest/guestAccountIndex"` path contract can conflict with current flattened group route ownership and normalize/fallback to `/`.

## Pinpointed Ownership Conflict
Incorrect initial navigation ownership is claimed by resolver path contract, not by auth-state logic:
- Resolver assumes canonical guest landing path `"/guest/guestAccountIndex"`.
- Current route topology is group-based under `(guest)` and root default still resolves `/`.
- This mismatch creates competing default/target behavior and enables oscillation.

## Conclusion
Auth state is stable and bootstrap completes correctly.
Oscillation is a route ownership/path-contract mismatch between:
- root default `/` resolution, and
- resolver’s hardcoded guest landing target.

The incorrect ownership claim is at the resolver target path layer, not auth resolution.
