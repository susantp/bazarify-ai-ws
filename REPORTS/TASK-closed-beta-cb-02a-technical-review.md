# CB-02A source and lifecycle technical review

**Status:** Read-only review of the finalized CB-02A policy against the current resolver-verified local source. Findings are source evidence only; no tests, database/provider inspection, live probing, implementation or sibling edits occurred. The seven approved decisions are policy, not technical sign-off.

## Problem statement and verdict

CB-02A must be specific enough to guide lifecycle work without treating missing application code or provider evidence as complete. The user-approved policy is internally consistent after the final SMS-deadline clarification. The source supports a partial inventory, but cannot establish hosted stores, alerting, restore controls or operational proof.

**Verdict:** policy review is complete; the CB-02A technical-readiness gate remains open. Non-destructive lifecycle/state modeling can be planned. Do not start irreversible anonymization or claim CB-02A ready for closed-beta launch until the P1 data, legal, provider and restore decisions below have evidence.

## Source snapshot

Each root was resolved from Brain immediately before inspection. These local worktrees were clean on `release-next` at the recorded HEAD; remote tracking and deployed SHAs were not fetched or verified.

| Key | Local HEAD | Inspection boundary |
|---|---|---|
| Backend | `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | Auth, OTP, roles, user/address, order and Redis source |
| Vendor | `94bb51bf1e1f68663b873d620203815cf448cf22` | Session cookie, workspace and client auth source |
| Consumer | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | BFF auth routes and transport source |
| Mobile | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | Token storage, logout and native route transitions |

## Review of the seven approved decisions

| Decision | Current-source result | Severity / owner / next gate |
|---|---|---|
| 1. Manual beta phone recovery | The inspected Backend OTP call sites are vendor signup and password reset; no deletion recovery or account-ownership recovery flow was found. Replacement-phone OTP and owner approval remain requirements only. | **P1 — Backend + platform owner.** Define an auditable ownership-check procedure and prove no recovery path bypasses fresh deletion OTP. |
| 2. OTP outage and informational SMS | Vendor signup OTP uses a two-minute Redis code that is deleted on check. A local static provider accepts a configured code and has a source default; provider selection is environment-configurable. Vendor auth has a three-per-minute limiter keyed by submitted credential, plus a development-only persona/header bypass. No account-deletion OTP or informational-notification outbox was found. | **P1 — Backend + CB-05 provider owner.** Prove production rejects the local provider and bypass, add per-IP and per-identity send/check limits, and test retry/exhaustion/deadline behavior. Hosted `APP_ENV`, provider and limiter configuration remain unknown. |
| 3. Retained transactions and severed buyer links | Order-address snapshots have recipient, phone, destination, GPS/place, label and note fields. Financial and actor relations include restrictive foreign keys in the inspected schemas. This confirms the minimization problem, not which exact identifiers are legally necessary. | **P1 — Backend + legal/accounting reviewer.** Approve the field-by-field six-year matrix and tombstone/foreign-key design; synthetic tests must prove severing and no same-phone history reassociation. |
| 4. Six-year append-only admin audit | No deletion-specific append-only audit or operational deletion register was found in the inspected Backend paths. Existing auth logging includes bearer/header material and therefore does not satisfy the audit requirement. | **P1 — Backend + platform owner + legal/security.** Define immutable event storage, restricted actor-ID mapping, correction semantics and separation from the minimal restore register; prove with synthetic append-only and authorization tests. |
| 5. Transfer and one store/vendor | The store migration uniquely constrains non-null `assigned_vendor_user_uuid`, which structurally limits each assigned user to one store row. It does not prove that vendor identity maps one-to-one to that user across invites/memberships, nor implement transfer approval, two-party OTP or closure rules. | **P1 — Backend/Vendor + platform owner.** Verify identity-to-store mapping and all assignment/membership paths, then test approved transfer, replacement, closure and historical business-record preservation. |
| 6. Monitoring, escalation and dashboard | No deletion processor, hourly status, day 14/21/27/30 escalation or restricted retry/resume dashboard was found in inspected app source. No alert provider/destination was verified. | **P1 — Backend/Vendor + CB-09 contact owner.** Specify authorized dashboard roles and audit, and provide sanitized provider/recipient evidence before beta. |
| 7. Backup replay | No protected deletion replay register or restore gate was established from the inspected application source. Infra, actual backup providers and backups were out of scope and not inspected. | **P1 — Backend + authorized service owners.** Document the register separately from the audit; verify isolated restore/replay and 30-day retention with authorized evidence. No backup was accessed. |

## Cross-cutting security and lifecycle findings

1. **P0, treat as exposed:** Consumer `src/modules/core/utils/axios.util.ts:4-11` contains a bearer-shaped authorization value in tracked source. `authAxiosInstance` is used by credential login/registration routes as well as the OAuth proxy. Its current validity and owner are unknown; no request or credential test was made. The value is intentionally omitted here. Consumer and the credential owner must treat it as compromised and use their separately authorized secret-revocation process.
2. **P1:** Backend `Modules/AuthManagement/app/Http/Controllers/CredentialsLoginController.php:27-31` retains a commented local credential override. Its value is omitted. Treat it as exposed source material and determine whether associated credentials require revocation. This path is commented out in the inspected source; no active login bypass is claimed.
3. **P1:** Backend logs all request headers in `UserController.php:23` and `Vendor/ShowVendorUserController.php:27`, logs the OAuth login response (which contains the generated token) in `OAuthLoginController.php:31,44`, and logs SMS provider responses/phone suffixes in `SparrowSmsVerificationService.php:59-73`. Vendor logs JWT payload/token fields in `src/modules/auth/data/lib/auth-lib.ts:26-47` and the full auth user in `src/modules/auth/data/auth-service.ts:16`. Source evidence does not establish deployed log retention or historical exposure. CB-03 must remove sensitive fields and verify capture-based tests.
4. **P1:** `config/sanctum.php:31` sets personal-access-token expiration to `null`. Mobile applies a client-side TTL and stores tokens with Expo SecureStore, but client expiry is not server revocation. Mobile logout clears local storage/session only (`src/modules/auth/session/sessionController.ts:91-100`); no general consumer logout route exists in the inspected Backend auth routes. Password reset does not revoke outstanding tokens in its inspected controller. Vendor’s logout route does revoke all user tokens, while web cookie clearing and Redis cleanup are separate; session behavior needs one explicit contract across clients.
5. **P1:** Vendor’s cookie is an HS256 JWT created with `SignJWT` and checked with `jwtVerify` (`src/modules/core/lib/utils.session.ts:54-72,132-140`): it is signed, not encrypted. It is HttpOnly, SameSite Strict and Secure when `NODE_ENV=production`, with a seven-day expiry. Vendor auth helpers also log JWT payloads and a full auth-user object. The cookie contains a bearer token, so deployed cookie attributes, logging and backend revocation must be verified.
6. **P1:** Consumer OAuth callback moves the Backend bearer from the callback response into a `bazzarify://` URL query (`src/app/api/v1/auth/callback/route.ts:7-21`). Review the state/PKCE and leakage boundary; this read-only source review did not test any callback.
7. **P2:** Vendor `VendorLoginController.php:22-38` authenticates credentials and issues a token without an explicit vendor-role check in that action; consumer credential login is also a generic Backend auth call. Downstream Backend role/tenant checks exist in parts of the route tree, but issuance-to-persona separation and full route coverage need proof.
8. **P2:** Vendor’s limiter bypass is guarded by `APP_ENV` being local/development/dev, a fixed verification header and a small source-listed persona allowlist (`Modules/AuthManagement/app/Providers/RouteServiceProvider.php:72-85`). This is a source-level guard, not proof of production config. The default limiter uses only the supplied credential when present (`:31-38`). Keep personas and bypasses unavailable in production and add an independent IP dimension.
9. **P2:** `src/modules/core/utils/authGuard.tsx:1-10` is a pass-through. `AuthTransitionResolver` redirects unauthenticated users from private route paths (`src/modules/auth/components/AuthTransitionResolver.tsx:84-100`), but that is client navigation, not authorization. Preserve Backend role/tenant checks on every sensitive operation and test direct-link/bootstrap states.

## Root cause and affected modules

The policy describes cross-store deletion, audit, provider and restore behavior, but these are not represented by one server-owned lifecycle or verified operational contract. Authentication and session behavior is split across Backend Sanctum, Vendor cookie/Redis code, Consumer BFF token forwarding and Mobile SecureStore/client state.

Affected areas are Backend AuthManagement/Core/OrderManagement/Consumer, Vendor auth/workspace, Consumer auth proxy, Mobile session/route UX, provider/environment operations, and the closed-beta CB-02/CB-03/CB-05/CB-09 plans. No Infra source was inspected.

## Recommended next decisions and acceptance gates

- Legal/accounting reviewer approves exact retained transaction/vendor fields and restricted exceptions before destructive code.
- Platform owner defines manual recovery evidence, transfer approval evidence, audit operator and exception procedure; CB-09 owners verify alert destinations.
- Backend, Vendor and Consumer owners determine whether the source-contained bearer and commented credentials are live/current and perform revocation/rotation only through separately authorized operations.
- CB-05 supplies sanitized deployed environment, OTP provider, secret-source, token lifetime, logging and provider-retention evidence. Do not infer these from local defaults.
- Tests later prove production cannot select local OTP or verification bypass; login/register personas are least-privileged; OTP send/check is single-use, rate-limited and non-enumerating; every sensitive route is role/tenant-scoped; and revocation works across clients.
- CB-02B may begin non-destructive preflight/state design. Deletion/anonymization, cross-store purge and restore replay remain blocked on the legal field matrix and approved provider/restore evidence.

## Assumptions and verification boundary

All findings above are from the listed local source refs only. No test suite was run; no secrets were copied into this report; no credentials, provider, deployed environment, user data, backup or external service was accessed. Remote and deployed SHAs remain unknown.
