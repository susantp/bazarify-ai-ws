# CB-03 authentication and security hardening — analysis

## Problem statement

CB-03 is a P0 closed-beta security story. Authentication spans Backend Sanctum and OTP providers, Vendor’s server session/workspace layer, Consumer’s BFF token transport, and Mobile’s native token storage and route state. Current local source contains credential-shaped material and sensitive logging, while production provider configuration, token lifetime, and deployed route protections remain unverified. CB-03 must establish a production-safe baseline before inviting users or depending on OTP/session revocation for CB-02.

This analysis is documentation only. It uses read-only local source, makes no claim about active credentials or deployed behavior, and does not authorize credential tests, production probing, rotation, deployment or code changes.

## Existing planning artifacts

The master plan contains the CB-03 story, but no separate CB-03 analysis or plan existed when checked. This analysis and its paired plan are the first detailed CB-03 documents. The finalized CB-02 policy/contract and the CB-02A technical review inform dependencies; CB-10 remains the owner of invite enforcement.

## User-approved CB-03 security decisions (2026-12-17)

These are approved policy. They do not establish implementation or hosted evidence.

1. **Credential incidents:** the user/platform owner owns incident decisions. Agents detect, report and propose only; revocation or rotation requires explicit authorization. Treat suspected exposure as compromised pending investigation. No hardcoded credentials, including comments; use managed secrets. Require automated secret scanning across Backend, Vendor, Consumer and Mobile at pre-commit and CI. Document confirmed incidents with sanitized findings only.
2. **Redaction and retention:** redact before logs leave each application in every environment, including production. Never log raw auth headers/payloads, tokens, passwords, OTPs, cookies, secrets or PII. Use sanitized structured events and mandatory leakage tests. Elevated production debug is owner-approved, audited, automatically expires and retains the same redaction. App logs retain 90 days; separately approved admin audits retain six years.
3. **OTP:** six-digit OTP validity is five minutes. Five failed checks cause a 15-minute lockout. Resend cooldown is 60 seconds; per-phone send limits are five in 15 minutes and 15 per day. Separate OTPs by purpose; a new OTP invalidates the prior code without resetting failures. Repeated lockouts use progressive cooldown and admin alerts. Backend enforces counters and state. Fresh OTP remains mandatory for CB-02 and sensitive operations.
4. **Non-production isolation:** retain local development conveniences only with explicit opt-in. Production dev routes and test-persona bypasses are unavailable. Unsafe configurations/deployments fail closed. Tests must prove isolation. No static OTP, test persona or bypass in production.
5. **Session lifetimes:** access-token / idle / absolute limits are buyer 30 minutes / 30 days / 90 days; vendor and staff 15 minutes / 12 hours / 7 days; platform admin 15 minutes / 30 minutes / 12 hours. Automatic renewal uses refresh-token rotation. Background activity does not extend idle; the absolute cap always applies. Sensitive operations require fresh OTP.
6. **Concurrent sessions and revocation:** buyer 5, vendor/staff 3, platform admin 1. Provide active-session UI and remote logout. On a limit breach revoke the oldest session and notify the user about the new device. Server supports current-session and all-session revocation. Sensitive changes revoke applicable sessions; compromise, recovery, deletion confirmation, suspension and phone change revoke all. Offline logout clears locally immediately and clearly reports that server revocation is unconfirmed.
7. **Phone and OAuth:** phone OTP is primary. Defer optional social login until after beta. Any required OAuth authorization uses authorization code plus PKCE; never put access tokens in redirects. Future social accounts require verified phone and applicable invite, and cannot auto-link without explicit verification.
8. **Tenant authority:** protected resources use strict tenant isolation and deny by default. Laravel is authoritative on every request. Staff require explicit grants. During beta, delivery, branding and staff management are vendor-owner-only. Platform access into a private tenant requires a justified, audited action and never silent impersonation. Resolve existing admin/owner role semantics; retain CB-02’s approved, narrow, audited exceptions.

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

1. **P0, suspected credential exposure:** a bearer-shaped value is committed in Consumer source and a commented credential override exists in Backend. Treat suspected exposure as compromised pending investigation. The user/platform owner owns the incident; an agent only reports evidence and proposals. Revocation/rotation requires explicit owner authorization. No value is included here.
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

## Remaining implementation decisions and evidence

- Select the exact progressive cooldown curve, repeated-lockout threshold and admin alert trigger during implementation; keep the approved base 5-attempt/15-minute lockout and send limits unchanged. Specify atomic counter reset behavior and purpose-specific challenge binding.
- Define the authoritative sensitive-operation list and fresh-OTP recheck window; include account/phone change, tenant ownership transfer, role/grant changes and destructive privacy actions as candidates for explicit review.
- Specify the safe channel and failure behavior for new-device notifications, and exact active-session fields/actions. Prove that background refresh does not extend idle lifetime.
- Map current Laravel platform-admin, tenant-admin, vendor-owner, vendor and staff roles to the approved ownership matrix. Define the justification fields, reviewers and audit event for private platform-tenant access. Preserve CB-02 exceptions as separate, narrowly authorized actions.
- Confirm deployed OTP provider, managed-secret stores, route/bypass configuration, proxy trust/IP source, token session configuration, app-log/export destinations and log TTL using sanitized CB-05 evidence. No runtime value was inspected here.
- Confirm deployment controls can block unsafe builds/releases and run pre-commit/CI scanners in each application repository. Do not store scan findings that expose values.
- Keep optional social login disabled/deferred during beta. For post-beta, define the verified-phone/invite account-link migration and user recovery UX before enabling it.
- The user/platform owner remains the credential-incident authority; credential owners provide sanitized investigation findings. Agents must not revoke, rotate, contact providers or alter accounts without explicit authorization.

## Verification steps and gate

Before implementation, reconcile current local and deployed refs. Later verification must include route tests for production/dev config and conflicting env values; OTP purpose, TTL, resend, send/check cap, lockout/backoff and replay tests; role/tenant cross-app tests; session lifetime, concurrency, refresh and revocation tests; OAuth code+PKCE/callback replay tests; automated secret scan and synthetic log capture proving no credentials, OTPs, bearer tokens, cookies, full headers or PII. Verify owner-approved debug expiry and persistent redaction. Obtain sanitized deployed denial/config and provider evidence under CB-05. Do not use test accounts or production access until separately authorized.

No tests or live checks were run for this analysis. The eight user-approved policy decisions above are inputs to implementation, not evidence of enforcement. Resolve the listed implementation details and obtain the required source, test and sanitized hosted evidence before APPLY or release acceptance.
