# Behavioral Inconsistency Report

## Title
Router mount occurs before auth-transition ownership for OAuth callback deep link (`/oauth-native-callback`).

## Date
2026-02-18

## Scope
- Mobile: `/Users/apache/techbizz/bazzarify-app`
- Consumer verification only: `/Users/apache/techbizz/bazzarify-consumer`

## 1) Callback Entry Verification (consumer)

Consumer callback emits the app URL in this exact format:
- `bazzarify://oauth-native-callback?token=<token>&success=true`

Evidence:
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:18`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:19`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:20`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:21`

Matching status against Expo Router files:
- No route file exists for `oauth-native-callback`.
- Therefore this path is not a declared screen route and resolves as an unmatched pathname when the app receives the deep link.

Evidence:
- Route file scan in mobile app returned no `oauth-native-callback` file under `app/**`.

## 2) Initial Route Resolution Chain (mobile)

Initial mount chain:
1. Root layout mounts providers and app layout.
   - `/Users/apache/techbizz/bazzarify-app/app/_layout.tsx:15`
   - `/Users/apache/techbizz/bazzarify-app/app/_layout.tsx:22`
2. `AppLayout` mounts `BootstrapProvider` then `CoreProviders`.
   - `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx:8`
   - `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx:9`
3. After bootstrap ready, `CoreProviders` mounts `AuthTransitionResolver` and the guest/auth stack tree based on `authStatus`.
   - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:45`
   - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:50`
   - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:51`
4. Resolver reads current pathname through `usePathname()` (this is where `/oauth-native-callback` is observed in runtime).
   - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:64`
   - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:67`

During guest state, mounted stack is `GuestRoot`; it includes `+not-found` fallback.
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:28`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:31`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:34`

Conclusion for this step:
- The callback path is first handled by router matching inside the mounted root stack (guest at that moment), not by resolver preemption.

## 3) Router Matching Behavior

Observed behavior from current tree:
- Top-level route groups are declared via file system (`/(guest)` and `/(app)/(tabs)` routes).
- For guest state, `GuestRoot` mounts a stack with the `(guest)` group plus `+not-found`.
- Since `/oauth-native-callback` does not map to any declared route file, it is unmatched and falls back to `+not-found`.

Evidence:
- Guest stack includes `+not-found`: `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:34`
- Not-found component is explicit unmatched UI: `/Users/apache/techbizz/bazzarify-app/app/+not-found.tsx:8`
- Not-found text rendered: `/Users/apache/techbizz/bazzarify-app/app/+not-found.tsx:13`

## 4) Rendered Component During Flicker

When `authStatus = guest` and pathname is `/oauth-native-callback`, rendered screen is `NotFoundScreen` from:
- `/Users/apache/techbizz/bazzarify-app/app/+not-found.tsx`

Reason:
- Path has no file-system route and guest stack explicitly mounts `+not-found` as fallback.

## 5) Resolver Timing

`AuthTransitionResolver` cannot own first paint because navigation replace is delayed by effect timing and gating:
- It waits until root navigation state is ready (`isNavReady`).
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:65`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:66`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:112`
- It waits for a pending auth transition to be registered in a previous effect.
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:73`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:116`
- `router.replace(target)` executes only in the second effect after those conditions pass.
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:111`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`

Therefore, unmatched callback route can render before resolver replacement runs.

## 6) Ownership Conclusion

First render ownership belongs to Expo Router mount/match of the currently mounted auth tree (`GuestRoot` while auth is still guest), which resolves unknown callback path to `+not-found`. Post-auth corrective navigation ownership belongs to `AuthTransitionResolver`, but only after navigation readiness and transition gating in effects. This split explains the transient callback-path flicker: router mount decides first frame; resolver decides later transition.

## Drift Checks (Read-only)

1. No screen file for callback path:
- `app/**` file scan shows no `oauth-native-callback` route file.

2. No explicit navigation to callback route:
- Search found only redirect URI construction path string, not `router.push/replace` to callback path.
- Evidence: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:31`

3. Entry via deep-link resolution:
- Mobile opens OAuth browser session with redirect URI (AuthSession flow):
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36`
- Consumer returns deep-link redirect to app callback URI:
  - `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:21`

No code changes were made in mobile or consumer for this task.
