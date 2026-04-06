# Mobile Auth Redesign Implementation

## Objective
Replace the Expo app's layered auth patches with one session authority, one auth navigation coordinator, storage-only persistence helpers, and side effects that react to session state instead of mutating it inline.

## Implemented Shape
- Added `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authSessionAtom.ts` as the canonical runtime auth state:
  - phases: `bootstrapping`, `guest`, `authenticating`, `authenticated`, `logging_out`, `reauth_required`
  - event channel for `login_succeeded`, `logout_completed`, and `session_expired`
- Converted legacy auth atoms into derived compatibility surfaces:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authStatusAtom.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/tokenAtom.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/userAtom.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authRouteHoldAtom.ts`
- Refactored `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts` into storage-only helpers:
  - persisted token expiry
  - persisted user parsing/cleanup
  - persisted session restore
- Added `/Users/apache/techbizz/bazzarify-app/modules/auth/session/sessionController.ts` as the only runtime auth mutation authority:
  - begin authentication
  - complete authenticated session
  - clear/logout session
  - require reauth
  - sync runtime state from persisted session
- Added `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/routePolicy.ts` so auth-entry/private/public classification comes from one source.

## Bootstrap And Routing Changes
- Replaced bootstrap-time auth/data fan-out with session restoration first:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useAuthSessionBootstrap.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/bootstrapProvider.tsx`
- Reworked `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx` to render from session phase instead of `authStatus + authRouteHold`.
- Rewrote `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx` into a narrower coordinator:
  - consume post-login redirect intent
  - redirect authenticated users away from auth-entry routes
  - redirect guest/reauth users away from private routes
- Updated `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts` and `/Users/apache/techbizz/bazzarify-app/modules/core/utils/protectedNavigation.ts` to use the shared route policy.

## Side-Effect Decoupling
- Added `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useAuthSessionEffects.ts`:
  - login success toast from session event
  - session-expired toast from session event
  - cart/address hydration after authenticated session entry
  - cart/address refresh on foreground resume while authenticated
- Removed direct login/register success toasts, route-hold writes, and inline order hydration from:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/RegisterScreen.tsx`
- Updated logout and 401 handling to mutate session state only:
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`

## Governance Updates
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md` to record the governed pattern:
  - single mobile session authority
  - storage-only persistence helpers
  - phase-derived pending UI
  - route policy as shared authority
  - bootstrap/session restoration separated from authenticated data hydration
- Updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md` and `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md` for the redesign record.
