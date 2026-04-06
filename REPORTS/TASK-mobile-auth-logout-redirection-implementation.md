# Task Implementation

## Title
Stabilize mobile auth, logout, and auth-domain redirection

## Changes Applied
- Reworked the auth transition lifecycle in `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx` so resolver-owned transitions now:
  - handle `guest -> authenticated` and `authenticated -> guest` transitions
  - correct invalid steady-state auth paths (`authenticated` user on `/auth/*`, guest user on protected private routes)
  - release route-hold from resolver-owned transition handling instead of a timer in `CoreProviders`
- Simplified `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx` so root providers no longer race the resolver by auto-releasing auth route hold on a timeout.
- Centralized authenticated session persistence in `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts` by adding one canonical authenticated-session writer and expanding auth-session clearing to reset:
  - token
  - user
  - cart
  - selected delivery address
  - address list/draft
  - orders
  - order statuses
- Added intentional-logout handling that clears any stored auth redirect target before clearing the local session, so manual logout does not carry stale protected intent into the next login.
- Tightened protected redirect classification in `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts` so only true private capability routes are preserved as post-login redirect targets.
- Updated credential login and register flows to use the same session-writing path and auth route-hold behavior:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/RegisterScreen.tsx`
- Decoupled post-login order hydration from session establishment so a user session can still complete even if order hydration fails.
- Updated settings logout UI:
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/setting/index.tsx`
  - logout is now idempotent per tap sequence and exposes a temporary “Logging out...” state
- Keyed private account queries by token in `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/_layout.tsx` to avoid stale account/order cache reuse across different authenticated sessions.

## Implementation Notes
- The root auth split remained intact: public capability tree stays mounted, private tree mounts only when authenticated, and auth transition navigation remains resolver-owned.
- No backend logout API was introduced in this slice because the current app/backend surface still has no implemented logout endpoint; this slice fixes local session lifecycle correctness and route ownership.
- The fix stayed within the Expo app repo and did not broaden into a larger route taxonomy redesign.
