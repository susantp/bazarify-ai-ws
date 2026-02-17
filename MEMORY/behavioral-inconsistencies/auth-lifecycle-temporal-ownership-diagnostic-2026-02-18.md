# OAuth Return As App-Lifecycle Event Diagnostic (Read-Only)

Date: 2026-02-18  
Scope: `mobile`, `consumer`, `vendor`, `api` repos only  
Mode: Investigation only (no code changes)

## 1) Memory Files Read (names only)
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/change-log.md`
- `MEMORY/behavioral-inconsistencies/google-oauth-login-instability-root-cause.md`
- `MEMORY/behavioral-inconsistencies/auth-lifecycle-temporal-ownership-diagnostic-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/auth-transition-authority.md`
- `MEMORY/behavioral-inconsistencies/mobile-oauth-structural-auth-ownership-implementation-2026-02-18.md`
- `INDEX/README.md`
- `MAP/behavior-map.md`

## 2) Repo System Map (mobile/consumer/vendor/api auth-related boundaries)
- Mobile initiates OAuth via consumer auth endpoint using `publicAuthUrl + redirect?provider=:provider` (`/Users/apache/techbizz/bazzarify-app/modules/core/configs/app.ts:4-6,22-24`).
- Mobile expects AuthSession completion result from `openAuthSessionAsync(...)` (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36`).
- Mobile app scheme is `bazzarify` and expo-router is active (`/Users/apache/techbizz/bazzarify-app/app.config.ts:7,58`).
- Consumer `/api/v1/auth/redirect` requests backend social redirect URL and 307-redirects browser there (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/redirect/route.ts:19-27`).
- Consumer `/api/v1/auth/callback` exchanges callback with backend and then redirects to `bazzarify://guest/login?token=...&success=true` (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:10,18-21`).
- API (AuthManagement) exposes `/login/social` and `/login/callback` (`/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/routes/api.php:29-30`).
- API callback handler returns JSON payload `{ token }`; it does not return mobile deep-link URL (`/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/OAuthLoginController.php:41-56`).
- OAuth token issuance authority is API service layer (`/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Services/Authentications/OAuthAuthentication.php:68,83-85`).
- Vendor repo has no mobile OAuth callback path in this flow; its auth is server-side web/session oriented (`/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts:33-50`).

## 3) Event Source Inventory (all events that can fire on OAuth return)

| EventName | File:Line | Trigger Condition | Reads | Writes | Can Navigate? |
|---|---|---|---|---|---|
| OAuth session completion result | `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36-51` | `openAuthSessionAsync` resolves | callback URL / `result.params` / query | returns token string | No router call in this function |
| OAuth failure branch | `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:41-43,55-57` | `result.type !== success` or token invalid | result metadata | throws error | No |
| Consumer callback deep-link redirect | `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:18-21` | Provider callback reaches consumer endpoint | backend callback response token | 307 redirect URL `bazzarify://guest/login?...` | Yes (HTTP redirect causing app URL open) |
| Expo-router deep-link route resolution (implicit) | Scheme + route ownership: `/Users/apache/techbizz/bazzarify-app/app.config.ts:7`; `/Users/apache/techbizz/bazzarify-app/app/(guest)/login.tsx:1` | App opened with `bazzarify://guest/login...` | incoming app URL | route state | Yes (navigation state changes via deep-link) |
| Login hook auth completion | `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:27-49` | token returned from OAuth service | user API response | token/user storage + `setToken` + `setAuthStatus` | No direct navigation |
| App foreground resume listener | `/Users/apache/techbizz/bazzarify-app/modules/core/utils/index.ts:9-13` | `AppState` changes to `active` | app lifecycle state | invokes bootstrap callback | Indirect |
| Bootstrap token task | `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts:46-49`; `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts:10-11` | startup and resume run | secure token state | auth atom updates via hydrateToken | No |
| Token hydration state derivation | `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:23-29` | token read complete | secure-store token | `setToken`, `setAuthStatus` | No |
| Core auth-tree mount selection | `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:45-52` | authStatus render update | `authStatusAtom` | mounted tree `(app)` vs `(guest)` | No imperative navigation |
| Auth transition resolver effect | `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:73-155` | auth status transitions and nav ready | authStatus, pathname, redirect intent | pending transition state | Yes (`router.replace`) |
| Unauthorized interceptor session clear | `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts:91-100` | API 401 | response/error + active path | clear auth session + set redirect intent | No direct navigation |

## 4) Timeline — OAuth Return Path 1 (normal success path)
- T0: User taps Google login (`handleOAuthLogin`) (`/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx:116`).
- T1: Mobile opens consumer auth redirect endpoint through AuthSession (`await openAuthSessionAsync`) (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36`).
- T2: Consumer redirects browser to provider (`NextResponse.redirect(redirectUrl)`) (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/redirect/route.ts:25-26`).
- T3: Provider callback reaches consumer callback endpoint; consumer redirects to `bazzarify://guest/login?token=...&success=true` (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:18-21`).
- T4: App foregrounds and URL delivery occurs; because deep-link path matches guest login route, router can resolve login screen (`/Users/apache/techbizz/bazzarify-app/app/(guest)/login.tsx:1`, `/Users/apache/techbizz/bazzarify-app/app.config.ts:7`).
- T5: AuthSession result handling parses callback token/success and returns token (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:46-58`).
- T6: `await handleAfterLoginFlow(token)` runs async user/order calls and persists token/user, then sets `authStatus="authenticated"` (`/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:27-49`).
- T7: CoreProviders renders authenticated tree (`/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:51`).
- T8: Resolver evaluates transition and may `router.replace(...)` to redirect intent or fallback profile (`/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:127-134,148`).

Async boundaries:
- T1 waits on browser session completion.
- T5->T6 waits on user/orders fetch and storage writes before auth atom completion.
- T6->T8 depends on render commit + nav ready effect scheduling.

## 5) Timeline — OAuth Return Path 2 (number-verification / alternate return)
- T0: Same login trigger as path 1.
- T1: AuthSession launched (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36`).
- T2: Alternate provider outcome returns non-success type or missing valid params; service throws (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:41-43,55-57`).
- T3: Login hook catch path records error + toast; no authenticated state mutation (`/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:66-75`).
- T4: App foreground resume may still trigger bootstrap rerun (`/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts:62`).
- T5: Hydration derives guest status from storage (`/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:23-29`).
- T6: Guest tree remains mounted; resolver has no guest->authenticated completion to execute.

## 6) Timeline — Cold Start After Successful Login (why restart “fixes”)
- T0: App starts, bootstrap provider gates UI (`/Users/apache/techbizz/bazzarify-app/modules/core/providers/bootstrapProvider.tsx:12-16`).
- T1: Bootstrap token task runs first (`/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts:46-49`).
- T2: Hydrate token sets `authStatus` from persisted token (`/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:23-29`).
- T3: CoreProviders mounts authenticated tree if token present (`/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:51`).
- T4: Resolver handles initial `/` and replaces to canonical auth landing (`/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:83-88,148`).

Why restart appears to fix:
- Cold start path is driven by persisted auth state + deterministic resolver transition, without requiring OAuth callback-time URL handling race.

## 7) Navigation Authority Map (every possible navigate/redirect trigger, file+line)
- Mobile resolver: `router.replace(target)` (`/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`).
- Guest account entry buttons: `router.replace("/(guest)/login|register")` (`/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx:29-30`).
- Password-reset guest redirects: (`/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx:46`, `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx:60`).
- Account order route replace: (`/Users/apache/techbizz/bazzarify-app/app/(app)/(tabs)/account/order/[status].tsx:25`).
- Consumer social redirect endpoint: `NextResponse.redirect(redirectUrl)` (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/redirect/route.ts:26`).
- Consumer callback endpoint: `NextResponse.redirect(appUrl)` to app scheme URL (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:21`).
- Vendor redirects are web-session route guards (not mobile OAuth flow) (`/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts:36,50`).

## 8) Authority Race Explanation (exactly which event wins, and why)
- OAuth return enters the system through both channels:
  - URL/deep-link navigation channel (consumer sends `bazzarify://guest/login?...`) (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:18-21`).
  - AuthSession completion data channel (`openAuthSessionAsync` result parsing) (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:36,46-51`).
- The visible first winner is URL/deep-link navigation because the app is foregrounded/opened by that deep-link and expo-router can resolve `/guest/login` route immediately (`/Users/apache/techbizz/bazzarify-app/app/(guest)/login.tsx:1`).
- Auth completion (token/user/authStatus) happens later, after async user fetch/order fetch/storage in `handleAfterLoginFlow` (`/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:27-49`).
- Resolver is the final navigation authority after auth status mutation and nav-ready effect pass (`/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:111-155`).
- Therefore: URL navigation can shape interim UI before resolver has enough state to enforce final auth-domain landing.

## 9) Minimal Root Conflict Statement (structural only)
- Consumer callback still emits a route-shaped app deep-link (`bazzarify://guest/login?...`) while mobile OAuth handling also expects AuthSession result-driven completion.
- This creates dual entry semantics on OAuth return: navigation event + data completion event.
- Final screen is determined only after asynchronous auth mutation and resolver execution, not at callback arrival.

---

## Drift Checks (Read-only)
1. Any auth-triggered navigation outside `AuthTransitionResolver`:
- No non-resolver watcher/effect that navigates specifically on auth-state mutation was found.
- Resolver nav source: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`.

2. Any OAuth redirect URI that looks like expo-router screen path:
- Mobile OAuth service uses non-route callback path `oauth-native-callback` (`/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:29-32`).
- Consumer callback still redirects to route-like `bazzarify://guest/login` (`/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts:18`).

3. Any root index/layout redirect depends on auth state:
- Root index currently loader-only, no auth redirect (`/Users/apache/techbizz/bazzarify-app/app/index.tsx:3-4`).

4. Any Linking listener that calls router navigation directly on URL receipt:
- No `Linking.addEventListener('url'...)`, `getInitialURL()`, or `useURL()` handlers found in mobile repo.
- URL-driven navigation is via scheme + expo-router route resolution, not custom listener code.
