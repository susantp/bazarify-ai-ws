# CB-03 authentication and security hardening — analysis

## Problem statement

CB-03 is a P0 closed-beta security story. Authentication spans Backend Sanctum and OTP providers, Vendor’s server session/workspace layer, Consumer’s BFF token transport, and Mobile’s native token storage and route state. Current local source contains credential-shaped material and sensitive logging, while production provider configuration, token lifetime, and deployed route protections remain unverified. CB-03 must establish a production-safe baseline before inviting users or depending on OTP/session revocation for CB-02.

This analysis is documentation only. It uses read-only local source, makes no claim about active credentials or deployed behavior, and does not authorize credential tests, production probing, rotation, deployment or code changes.

## Existing planning artifacts

The master plan contains the CB-03 story, but no separate CB-03 analysis or plan existed when checked. This analysis and its paired plan are the first detailed CB-03 documents. The finalized CB-02 policy/contract and the CB-02A technical review inform dependencies; CB-10 remains the owner of invite enforcement.

## Confirmed local source facts

The four configured siblings were resolved from Brain immediately before inspection. All were clean on local `release-next` at the HEADs below. These are local source refs only; no remote fetch or deployment comparison occurred.

| Sibling | Local HEAD | Auth/security evidence inspected |
|---|---|---|
| Backend | `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | Auth routes/controllers, OTP provider binding, limiter, Sanctum and tenant/role guards |
| Vendor | `94bb51bf1e1f68663b873d620203815cf448cf22` | JWS cookie, auth/Redis helpers and workspace capability checks |
| Consumer | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | Auth BFF routes, token forwarding and OAuth callback |
| Mobile | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | SecureStore token lifecycle, local logout and auth navigation |

### Backend

- `Modules/AuthManagement/routes/api.php:18-38` places guest credential registration/login and password reset under a shared `guest` plus `throttle:10,1` group; protected user/admin routes use `auth:sanctum`. Admin user controllers check super-admin role in the controller; authorization management routes also use `RequirePlatformAdministrator` (`:49-60`).
- Vendor signup/verify/login routes are guest endpoints under named `vendor-auth` throttle; vendor profile/logout routes use Sanctum (`Modules/AuthManagement/routes/vendor.php:10-19`). Vendor OTP verification is used in signup and password reset; no account-deletion OTP route was found.
- `Modules/AuthManagement/config/misc.php:10-15` lets `OTP_PROVIDER` override provider selection. Its default chooses local static OTP when `APP_ENV=local`, otherwise Sparrow; local static OTP has a source-default code. Provider binding accepts local, Sparrow or Twilio (`AuthManagementServiceProvider.php:163-178`). Source has no production fail-closed assertion against an explicit or mistaken local selection.
- The `vendor-auth` limiter permits three attempts/minute keyed by supplied credential, falling back to IP only when credential is absent (`AuthManagement/app/Providers/RouteServiceProvider.php:31-39`). A test-persona throttle bypass requires local/development/dev environment, a source-defined verification header and an allowlisted persona (`:72-85`). Production exclusion is source code, not deployed config proof.
- Backend logs all buyer and vendor-user request headers (`UserController.php:23`, `Vendor/ShowVendorUserController.php:27`), OAuth request/response data including the login response (`OAuthLoginController.php:31,44`), and SMS provider response/phone suffix details (`SparrowSmsVerificationService.php:59-73`). Credential login omits the password from its request log but still logs the remaining credential fields (`CredentialsLoginController.php:25`). A commented local credential override remains in that controller (`:27-31`); its contents are intentionally omitted and its validity is unknown.
- `config/sanctum.php:31` sets personal-access-token expiration to `null`. Vendor logout deletes all Sanctum tokens for the user (`VendorLoginController.php:40-44`). The password-reset controller does not revoke existing tokens in the inspected path. The generic buyer auth route group has no logout endpoint in `AuthManagement/routes/api.php`.
- Vendor credential login issues a Sanctum token after password authentication without an explicit vendor-role check in that action (`VendorLoginController.php:22-38`). The consumer credential endpoint proxies the generic Backend login. Some downstream routes apply role/tenant checks; token issuance and complete route coverage still need a persona-by-persona audit.

### Vendor portal

- The session cookie is created as an HS256 JWT and verified as a JWT, not encrypted. It embeds the Backend bearer and user identifier, is HttpOnly, SameSite Strict, Secure only when `NODE_ENV=production`, and has a seven-day expiry (`src/modules/core/lib/utils.session.ts:42-72,132-140`). Hosted flags/secret strength are unknown.
- Session helpers log JWT payloads/token-bearing fields (`src/modules/auth/data/lib/auth-lib.ts:26-47`) and the complete auth-user object (`src/modules/auth/data/auth-service.ts:16`). The auth-user schema includes a token field (`src/modules/auth/domain/schemas/UserSchema.ts:66`).
- `requireWorkspaceCapability` performs server-side Vendor page checks and tenant/workspace data is derived from Backend data and request host (`src/modules/auth/domain/requireWorkspaceCapability.ts:34-65`). This is useful existing structure, but it does not prove every route/action/API is covered.
- The inspected Vendor sign-out/401 flow clears its browser cookie and local Redis cache, but no call to the Backend logout endpoint was found. The helper caches auth-user data by token (`auth-lib.ts:52-65`) while its cleanup deletes a Redis entry by user UUID (`:108-121`); reconcile cache keys and server-token revocation in implementation.

### Consumer BFF

- `src/modules/core/utils/axios.util.ts:4-11` has a bearer-shaped authorization value in tracked source. `authAxiosInstance` is used for credential login/registration and OAuth (`src/app/api/v1/consumers/auth/login/credentials/route.ts`, `register/credentials/route.ts`, `src/app/api/v1/auth/redirect/route.ts`, `callback/route.ts`). The value may be a credential; current validity/ownership are unknown. It was not used or disclosed in this review.
- Authenticated consumer routes require `x-api-token` and forward it as a Backend bearer (`src/app/api/v1/auth/user/route.ts:20-31`; order/address routes use the same tokenized client). The BFF is transport/schema boundary, not the identity or authorization authority.
- OAuth callback takes the Backend bearer from a GET callback response and places it in the `bazzarify://` redirect query (`src/app/api/v1/auth/callback/route.ts:7-21`). State/PKCE, URL redaction and deep-link leakage require a specific review.

### Mobile

- Native access tokens are stored with Expo SecureStore and have a client-side TTL (`modules/auth/utils/token.ts:1-72`; `modules/core/utils/secureStore.ts`). This does not provide server-side expiry or revocation.
- `logoutAuthSession` clears local token/user and authenticated state without a Backend request (`modules/auth/session/sessionController.ts:91-100`; `modules/account/hooks/settings/useSettingScreen.tsx:19-29`).
- `AuthTransitionResolver` redirects guest sessions from private route paths (`modules/auth/components/AuthTransitionResolver.tsx`); `modules/core/utils/authGuard.tsx:1-10` is a pass-through. Navigation is not a security boundary. Sensitive data and mutations must be denied by Backend role/tenant checks even for direct links or bootstrapping states.
- Mobile sends a token to Consumer via `x-api-token`; no direct mobile-to-Backend path was identified in the inspected auth transport. OAuth currently receives a bearer via a custom-scheme URL as described above.

## Highest-priority findings

1. **P0, credential exposure pending owner confirmation:** a bearer-shaped value is committed in Consumer source. Treat it as exposed, do not probe it, and use the separately authorized credential-owner process to establish ownership and revoke/rotate if required.
2. **P1, credential and log exposure:** a commented plaintext login override plus Backend/Vendor logs can disclose credentials, access tokens, request headers, phone suffixes, or personal user data. Source presence is confirmed; real-world validity, historical log access and hosted retention are unknown.
3. **P1, production OTP/session safety:** local static OTP is selectable by configuration and has a source fallback; the environment-scoped test-persona rate-limit bypass relies on `APP_ENV`. Sanctum has no configured PAT expiry, while Mobile logout is local-only and the Vendor cookie contains a bearer for seven days. Production settings and cross-client revocation are unknown.
4. **P1, auth response/token transport:** Consumer’s source default and OAuth GET/deep-link token flow need replacement or a reviewed short-lived one-time exchange. No callback was invoked.
5. **P2, persona and limiter boundary:** credential-only rate limiting can be rotated across credentials; Vendor token issuance has no explicit persona check at that call site; every route/action and cross-app role/tenant scope needs explicit proof. Existing Vendor capability and Backend role guards are starting points, not full coverage evidence.

## Root cause analysis

Security controls evolved independently at each application boundary. Backend provider choice and limiter behavior rely on environment configuration; client logout and server token revocation are separate; bearer values cross BFF and deep-link boundaries; and debug logging operates outside an agreed secret/PII policy. There is no shared, verified session lifetime, revocation, persona or production-isolation contract.

## Affected modules

- Backend AuthManagement/Core, Sanctum token configuration, Vendor/Tenancy auth middleware and OAuth/SMS integration.
- Vendor session cookie, token-keyed Redis cache, server actions and workspace capability guards.
- Consumer auth BFF routes, axios configuration, OAuth callback and request logging/error boundaries.
- Mobile token persistence, auth transition, logout and OAuth callback processing.
- CB-02 fresh-OTP and session-revocation prerequisites; CB-05 deployed environment/provider evidence; CB-10 invite enforcement.

## Dependencies and boundaries

- CB-01 production/country/runtime decision is recorded; actual environment remains unverified.
- CB-02 needs CB-03’s fresh OTP, session revocation and safe error/log contract for deletion/cancellation; CB-03 does not wait for destructive CB-02 work.
- CB-05 must supply sanitized host/provider/configuration evidence before any production-readiness claim. Source config is not proof of deployed settings.
- CB-10 owns invitation enforcement for buyers and vendors; a safe login/OTP route does not imply invite-only access.
- CB-04/CB-08 Play release work stays deferred. No Play credential/reviewer-account setup is part of CB-03.

## Assumptions and open decisions

- The source-contained Consumer bearer and commented Backend credential are treated as possibly exposed, not assumed active; owners must determine revocation through an authorized process.
- The approved maximum access/refresh-token lifetime, idle timeout, device-level revocation, and expected “log out this device” versus “log out all devices” behavior need owner approval.
- Agree per-IP, per-account/phone, per-device and global OTP send/check limits, lockout/cooldown, anti-enumeration responses, provider outage handling and audit fields. Fresh OTP remains mandatory under CB-02; informational notification SMS behavior is separately fixed by CB-02A.
- Decide whether password reset revokes all existing sessions and whether manual phone recovery requires additional owner approval/audit references. Do not add an OTP bypass.
- Review the OAuth one-time code/PKCE or equivalent exchange and custom-scheme callback assumptions, including nonce/state, replay, URL/log/referrer suppression and rollback.
- Confirm platform-admin/staff role issuance, invite-driven account creation and Vendor/Buyer persona membership in coordination with CB-10. No current source state proves closed-beta invite enforcement.
- Determine whether Vendor logout should revoke one token or all account tokens and align cookie/Redis/backend cleanup.
- Hosted environment, secret source/rotation, app-log retention, SMS provider and proxy/CDN logging evidence require authorized CB-05/owner evidence.

## Verification steps and gate

Before implementation, reconcile current local and deployed refs. Later verification must include route tests for production/dev config and conflicting env values, role/tenant cross-app tests, OTP attempt/single-use tests, token lifecycle/revocation across clients, callback replay/state checks, and synthetic log capture proving no credentials, OTPs, bearer tokens, full headers or PII. Obtain sanitized deployed denial/config and provider evidence under CB-05. Do not use test accounts or production access until separately authorized.

No tests or live checks were run for this analysis. Review findings and choose the approved session/OTP/callback decisions before APPLY.
