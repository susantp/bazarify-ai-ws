# CB-03 authentication and security hardening — plan

## Problem statement

Reduce authentication and credential-handling risk across Backend, Vendor, Consumer and Mobile before closed beta. CB-03 must remove source/log credential exposure, make verification/persona controls fail closed in production, define server-enforced token lifecycle and revocation, and prove every sensitive route is role/tenant scoped. CB-10 continues to own invite-only creation; CB-03 must not claim invite enforcement.

This is a documentation plan only. It authorizes no source edits, secret use or rotation, live test, deployment, provider action, account creation, Play work or external submission.

## Confirmed basis and assumptions

Use the evidence and limits in [CB-03 analysis](TASK-closed-beta-cb-03-auth-security-analysis.md). Current reviewed local `release-next` SHAs are Backend `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad`, Vendor `94bb51bf1e1f68663b873d620203815cf448cf22`, Consumer `a89c79dd1138d6353a82efaaa1672c4de32f73c6`, and Mobile `1abd4d51fdf94255d12ee3f493c40076dd19d2ba`. Re-resolve and reconcile each candidate and deployed ref before implementation.

Treat bearer-shaped source material, the commented credential override, and existing token/header logs as exposed until the owners establish otherwise. This plan does not test, reveal, revoke or rotate them. Treat actual production provider, environment, cookie attributes, token expiry, log retention and route access as unknown until CB-05 supplies authorized evidence.

## Scope

- Production fail-closed OTP provider and persona/bypass configuration.
- OTP request/check rate limiting, single-use/expiry, anti-enumeration and safe errors.
- Access-token lifetime, refresh/revocation, logout, password-reset and account-deletion session consequences.
- Backend role, platform-admin, vendor tenant/store and consumer ownership enforcement.
- Vendor cookie/cache/BFF token handling, Mobile secure storage/logout, and OAuth callback integrity.
- Credential/PII-safe logs and synthetic tests across all four application repositories.

Out of scope: implementing CB-10 invite controls, changing closed-beta product policy, production or provider access, secret rotation, account recovery bypass, Infra, Play testing/release, and user-data/backup work.

## Proposed phased implementation sequence

Each phase needs its own reviewed feature slice and Verification Gate. Reconcile current candidate and deployed SHAs before code. Keep synthetic identities and credentials out of source and public documentation.

### CB-03A — contain source and log exposure

**Owners:** Consumer and Backend, with Vendor and Mobile log owners. **Priority:** P0. **Dependencies:** user/credential owners must separately authorize any revocation or rotation; CB-05 evidence is needed for historical hosted logs.

- Remove committed bearer-shaped source configuration and commented credential material. Source changes must replace privileged fallback credentials with explicitly scoped environment configuration or user-scoped tokens; no checked-in usable bearer fallback.
- Redact Backend request headers, OAuth request/response payloads, generated tokens, OTP/provider response, phone suffixes and PII. Apply equivalent safe-field logging in Vendor, Consumer and Mobile, including authentication exceptions.
- Use structured event identifiers and non-sensitive diagnostics; ensure exception serialization does not emit request config/headers or session payloads.

**Acceptance:** repository search and tests find no credential literals, OTPs, bearer/session values or full auth headers in app logs; synthetic login/OTP/OAuth errors emit safe correlation and category fields only. Credential ownership and any required revocation are recorded through the authorized owner process, without embedding the value in Brain.

### CB-03B — fail-closed production verification and brute-force controls

**Owners:** Backend; CB-05 supplies hosted environment evidence. **Priority:** P0. **Dependencies:** CB-01 runtime decision, CB-02 fresh-OTP contract.

- Make local static OTP and test-persona throttle bypass impossible under production settings, even when explicit provider and environment values conflict. Fail closed at configuration/boot or route authorization.
- Keep verification personas and bypass allowlists out of production builds/configuration; replace public source values with non-production fixtures only where genuinely required.
- Apply independent per-IP and normalized account/phone/device controls for sends and checks, plus appropriate global/provider protection. Add bounded attempt counts, cooldowns, replay prevention, idempotent request semantics and neutral account responses.
- Keep CB-02 fresh registered-phone OTP mandatory during outages. Distinguish authentication OTP from CB-02A informational SMS; notification retry failure cannot bypass OTP or extend deletion deadlines.

**Acceptance:** automated route/config tests cover production, local and development, explicit local-provider selection, wrong/missing `APP_ENV`, the test header/persona combination and reverse-proxy IP handling. Production rejects every bypass and local fixed-code provider. OTP send/check tests prove expiry, single use, failed-attempt limits, dual-key throttling, safe enumeration behavior and no OTP/provider secrets in responses/logs.

### CB-03C — server token and session lifecycle

**Owners:** Backend, Vendor and Mobile; Consumer contract parity. **Priority:** P1. **Dependencies:** decision on lifetime and device/all-device logout; CB-02 needs revocation behavior for deletion/cancellation.

- Define server-enforced absolute and idle lifetimes, token rotation/refresh, ability/audience scope and revocation rules. Do not treat client-only expiry as revocation.
- Add explicit current-device and all-device revocation behavior; align Backend logout, Vendor cookie/Redis removal, Consumer transport and Mobile logout. Reconcile Vendor’s token-keyed cache and cleanup key.
- Decide and implement password-reset token invalidation and the CB-02 confirmation/cancellation lifecycle. Ensure a revoked token cannot be accepted through a stale cookie/cache.
- Preserve least-privilege token issuance for buyer, vendor, staff and platform admin. No static shared bearer is a substitute for user identity.

**Acceptance:** synthetic tests prove expiry and revocation at Backend and across Vendor, Consumer and Mobile; current-device logout has the approved scope; password-reset and CB-02 final confirmation revoke according to the signed contract; stale cache/cookie and replayed refresh fail; no unrelated users’ sessions or tenant state are exposed.

### CB-03D — role, tenant and OAuth/BFF boundaries

**Owners:** Backend, Vendor, Consumer, Mobile. **Priority:** P1. **Dependencies:** CB-03B/C, API envelope/schema parity, CB-10 invite boundary.

- Audit each sensitive API route, Vendor server action and page, Consumer proxy route and Mobile direct-link mutation against Backend user/role/tenant/store authorization. Route groups and client navigation are not authorization.
- Require persona/role eligibility when issuing buyer/vendor/admin tokens, not only when accessing a later page. Preserve the existing Vendor workspace capability and Backend admin checks, and cover every relevant action.
- Replace the OAuth bearer-in-query callback with a reviewed one-time, state-bound exchange (PKCE or equivalent) if compatible with the native flow. If transitional bearer delivery is retained, document and test strict lifetime, audience, replay, URL/log/cache/referrer and custom-scheme controls.
- Keep Mobile → Consumer → Backend for buyer flows. Consumer validates required tokens and envelopes but never creates identity or substitutes the Backend grant.

**Acceptance:** cross-role and cross-tenant synthetic matrices deny buyer/vendor/admin mismatches and foreign store/order/address access; API tests cover direct calls and stale/altered host context; public BFF routes cannot use a privileged shared credential; OAuth state/nonce replay and callback substitution are rejected; no bearer appears in URL, logs, cache or telemetry under the approved exchange design.

### CB-03E — integrated security readiness gate

**Owners:** all four repos, user/platform owner, CB-05 environment/provider owner. **Priority:** P0 release gate. **Dependencies:** CB-03A–D and authorized CB-05 evidence. CB-10 invite proof is a related separate gate.

- Run focused auth, provider, role/tenant, session and log tests on exact candidate SHAs.
- Capture sanitized production configuration/denial evidence and deployed SHAs through authorized read-only access. Confirm provider, token TTL/revocation, logging redaction and least-privilege reviewer access without probing credentials or real user data.
- Document operational incident/revocation and account lockout support actions. Keep reviewer-account instructions in the authorized release process, not source or public Brain artifacts. Defer Play-specific review until CB-04/CB-08 is resumed.

**Acceptance:** all CB-03 criteria map to test and sanitized runtime evidence; no credential/OTP/token/header/PII leak remains; production bypass/local provider tests fail closed; route/tenant and revocation proofs pass; owners approve outstanding incident and support procedure. CB-07 cannot pass its security gate until CB-03 and CB-10 are independently accepted.

## Cross-story dependencies

- **CB-01:** approved production/invitation/country decisions are policy inputs; runtime values remain unverified.
- **CB-02 / CB-02A:** CB-02B/C require fresh OTP, a server-visible state transition and session revocation. CB-03A/B/C must precede destructive deletion integration. No CB-03 shortcut may weaken the approved deletion OTP or SMS deadline.
- **CB-05:** sanitized hosted environment, provider, token and log/retention evidence is required for production readiness. Source-only tests do not replace it.
- **CB-10:** invite enforcement remains owned by CB-10; CB-03 supplies the production-safe auth/identity path and must not mark invite-only registration complete.
- **CB-07:** depends on separate CB-02, CB-03, CB-05 and CB-10 acceptance. CB-04/08 remain deferred.

## Decisions for user review before APPLY

1. **Credential exposure:** confirm the owners will treat the source-contained bearer and commented credential as exposed and use their normal authorized revoke/rotate process. No secret value is requested or included here.
2. **Token policy:** choose absolute/idle lifetime, refresh policy, device logout versus all-device logout, revocation on password reset, and how Vendor/Mobile sessions expire when offline.
3. **OTP controls:** approve per-IP/per-phone/per-device request and verification caps, cooldown/lockout, provider outage messaging and anti-enumeration policy. Keep OTP mandatory.
4. **Persona scope:** decide whether dev-only verification personas remain necessary, who owns them, how credentials are provisioned outside source, and how the production build proves they are absent.
5. **OAuth:** approve the one-time code/state/PKCE approach or the strict interim bearer redirect contract for native login.
6. **Role owners:** confirm who administers platform/staff roles and verifies that Vendor token issuance rejects non-vendor identities.
7. **Support and incident owners:** assign sanitized provider/log evidence, account lockout escalation and credential-compromise response. Play reviewer-account policy remains deferred.

## Side effects and rollback

Removing a shared source bearer may surface callers that accidentally depend on it. Shorter token lifetimes and server logout may require client refresh/login UX and careful multi-device behavior. OTP limits can affect vendor signup/password recovery during provider delays. OAuth changes can break existing deep links. Tenant checks may reveal previously permissive actions. Rollback must never restore exposed credential literals, unsafe logging, production OTP bypasses or tokens already revoked; migrate clients compatibly and preserve server-side denial defaults.

## Verification steps

- For each phase: review exact touched paths, run declared focused tests/type/lint checks, inspect logs from synthetic identities, and run envelope/React-key audits when routes or UI change.
- Prove production environment matrices and deployed configuration without exposing secret values; capture only sanitized outcomes.
- Verify identity separation, route permissions, token lifetime/revocation and OAuth exchange from each appropriate native/web boundary.
- At CB-03E, reconcile source/deployed refs, attach test outputs and sanitized runtime evidence, confirm no real credentials were exercised, then stop at the Verification Gate.

No tests, implementation, credential handling, provider action, live probe, deploy or Play work was done while preparing this plan.
