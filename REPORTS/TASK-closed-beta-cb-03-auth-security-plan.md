# CB-03 authentication and security hardening — plan

## Problem statement

Reduce authentication and credential-handling risk across Backend, Vendor, Consumer and Mobile before closed beta. CB-03 must remove source/log credential exposure, make verification/persona controls fail closed in production, define server-enforced token lifecycle and revocation, and prove every sensitive route is role/tenant scoped. CB-10 continues to own invite-only creation; CB-03 must not claim invite enforcement.

This is a documentation plan only. It authorizes no source edits, secret use or rotation, live test, deployment, provider action, account creation, Play work or external submission.

## Confirmed basis and assumptions

Use the evidence and limits in [CB-03 analysis](TASK-closed-beta-cb-03-auth-security-analysis.md). Current reviewed local `release-next` SHAs are Backend `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad`, Vendor `94bb51bf1e1f68663b873d620203815cf448cf22`, Consumer `a89c79dd1138d6353a82efaaa1672c4de32f73c6`, and Mobile `1abd4d51fdf94255d12ee3f493c40076dd19d2ba`. Re-resolve and reconcile each candidate and deployed ref before implementation.

Treat suspected source credential exposure as compromised pending investigation. The user/platform owner owns credential incidents; agents detect, report and propose only, with explicit authorization before revocation/rotation. This plan does not test, reveal, revoke or rotate credentials. Treat actual production provider, environment, cookie attributes, token expiry, log retention and route access as unknown until CB-05 supplies authorized evidence.

## Scope

- Production fail-closed OTP provider and persona/bypass configuration.
- OTP request/check rate limiting, single-use/expiry, anti-enumeration and safe errors.
- Access-token lifetime, refresh/revocation, logout, password-reset and account-deletion session consequences.
- Backend role, platform-admin, vendor tenant/store and consumer ownership enforcement.
- Vendor cookie/cache/BFF token handling, Mobile secure storage/logout, and OAuth callback integrity.
- Credential/PII-safe logs and synthetic tests across all four application repositories.

Out of scope: implementing CB-10 invite controls, changing closed-beta product policy, production or provider access, secret rotation, account recovery bypass, Infra, Play testing/release, and user-data/backup work.

The eight approved CB-03 decisions are summarized in the paired [analysis](TASK-closed-beta-cb-03-auth-security-analysis.md#user-approved-cb-03-security-decisions-2026-12-17). They are binding scope for this plan, not technical or hosted proof.

## Proposed phased implementation sequence

Each phase needs its own reviewed feature slice and Verification Gate. Reconcile current candidate and deployed SHAs before code. Keep synthetic identities and credentials out of source and public documentation.

### CB-03A — contain source and log exposure

**Owners:** Consumer, Backend, Vendor and Mobile; the user/platform owner owns credential incidents. **Priority:** P0. **Dependencies:** explicit user authorization is required before credential revocation/rotation; CB-05 evidence is needed for hosted logs.

Detailed source findings, evidence limits and the four proposed delivery slices are in the [CB-03A analysis](TASK-closed-beta-cb-03a-credential-logging-analysis.md) and [CB-03A plan](TASK-closed-beta-cb-03a-credential-logging-plan.md). Those drafts are local planning only; no implementation is claimed.

- Treat suspected credentials as compromised pending investigation. The user/platform owner decides assessment and any revocation/rotation; agents detect/report/propose only. Assess possible sensitive-personal-data exposure. Remove current literals and rescan. Historical invalidated credentials may remain if the owner confirms no residual risk; history rewrite needs separate approval and recovery plan. Keep a sanitized Brain register with finding, owner, decision and closure evidence.
- Run Gitleaks across Brain plus Backend, Vendor, Consumer and Mobile. Plan an initial full-history scan; potentially active credentials block release. Require local pre-commit and GitHub Actions push/PR checks; unresolved findings block merges. Exclusions are limited to verified false positives, safe fixtures, remediated history or individually owner-approved exceptions, with quarterly review. Never reveal findings in output/artifacts.
- Use the approved shared four-app structured event allowlist: timestamp, app, environment, event, severity, method, status, route template, correlation ID, duration and reason codes. Pseudonymize user/tenant/store IDs, mask/pseudonymize IP and minimize device data. Exclude PII, addresses/GPS, secrets, auth headers/cookies, full URL/query, financial details, raw bodies and unsanitized errors, including debug. Central redaction is before export; schema field changes require security review and owner approval.
- Keep Laravel Cloud/Vercel operational logs at 90 days maximum (shorter allowed), dedicated protected security events at 90 days, and separate admin/deletion audits at six years. The owner approves providers and verifies access/retention quarterly; no raw logs in Brain. Elevated production logging is off by default; owner approves each activation/extension, default 30 minutes and two-hour maximum per approval, with justification, narrow scope, audit, automatic expiry, same redaction, debug logs capped at seven days and `APP_DEBUG` off. Confirm Mobile telemetry and provider feasibility.

**Acceptance:** owner-approved incident and sensitive-personal-data assessments are complete without revealing values; remediations are rescanned, and any historic invalidated credential retained is confirmed as having no residual risk by the owner. Gitleaks full-history scan covers all five repos; local pre-commit and mandatory GitHub Actions push/PR checks block unresolved findings, and every baseline exclusion is eligible, owner-approved and quarterly reviewed. Four apps emit only the approved allowlist with pseudonymization/minimization; central pre-export tests show prohibited data absent even in debug. Provider evidence proves operational and protected security logs expire within 90 days, admin/deletion audits remain six years, access is quarterly reviewed, and elevated logging enforces the approved owner approval/duration/audit/expiry while `APP_DEBUG` stays off. Any unsupported provider requirement blocks readiness pending an owner decision.

### CB-03B — fail-closed production verification and brute-force controls

**Owners:** Backend; CB-05 supplies hosted environment evidence. **Priority:** P0. **Dependencies:** CB-01 runtime decision, CB-02 fresh-OTP contract.

- Preserve local development conveniences behind explicit opt-in. Production dev routes and test-persona bypasses are unavailable; unsafe provider/configuration/builds fail closed. No static OTP, verification persona or bypass in production.
- Keep test fixtures outside production build/configuration and make production isolation mandatory in automated tests.
- Enforce six-digit OTP valid for five minutes. Five failed checks cause a 15-minute lockout. Resend is no sooner than 60 seconds; each normalized phone is limited to five sends per 15 minutes and 15 per day. Separate OTPs by purpose; new code invalidates the prior one without resetting failures. Backend enforces counters, progressive cooldown after repeated lockouts, and admin alerts.
- Keep CB-02 fresh registered-phone OTP mandatory during outages. Distinguish authentication OTP from CB-02A informational SMS; notification retry failure cannot bypass OTP or extend deletion deadlines.

**Acceptance:** route/config tests cover local, development and production; explicit local provider; missing/conflicting environment; dev route; test header/persona; and proxy IP handling. Production blocks every development path and unsafe deployment. OTP tests prove five-minute expiry, single use, five failures/15-minute lockout, 60-second resend, five-per-15-minute and 15-per-day send caps, purpose isolation, prior-code invalidation without failure reset, progressive cooldown/admin alert and non-enumerating errors. No OTP/provider secret reaches responses or logs. Fresh OTP remains mandatory during outages.

### CB-03C — server token and session lifecycle

**Owners:** Backend, Vendor and Mobile; Consumer contract parity. **Priority:** P1. **Dependencies:** the approved lifetime/revocation matrix below; CB-02 needs this server behavior for deletion/cancellation.

- Enforce access-token / idle / absolute lifetime: buyer 30m/30d/90d; vendor and staff 15m/12h/7d; platform admin 15m/30m/12h. Automatically renew with refresh-token rotation. Background activity never extends idle; the absolute cap always applies.
- Enforce concurrent-session caps: buyer five, vendor/staff three, platform admin one. Provide active-session UI and remote logout. At the limit, revoke the oldest session and notify the user about the new device.
- Support server revocation of current or all sessions. Sensitive changes revoke applicable sessions; compromise, recovery, deletion confirmation, suspension and phone change revoke all. Offline logout clears locally immediately and tells the user server revocation is unconfirmed.
- Require fresh OTP for the approved sensitive-operation matrix. Align Backend revocation, Vendor cookie/Redis cleanup, Consumer transport and Mobile logout; reject stale cookies/cache and replayed refresh tokens.
- Preserve least-privilege token issuance for buyer, vendor, staff and platform admin. No static shared bearer is a substitute for user identity.

**Acceptance:** tests prove each approved token/idle/absolute lifetime, renewal/rotation, no background idle extension, absolute cap, concurrency limit, oldest-session eviction, new-device notification, current/all-session remote logout, and specified revocations. Offline clients immediately clear locally and disclose uncertain server revocation. Fresh OTP is enforced for approved sensitive operations; stale cookie/cache and replayed refresh fail without affecting unrelated sessions/tenants.

### CB-03D — role, tenant and OAuth/BFF boundaries

**Owners:** Backend, Vendor, Consumer, Mobile. **Priority:** P1. **Dependencies:** CB-03B/C, API envelope/schema parity, CB-10 invite boundary.

- Audit each sensitive API route, Vendor action/page, Consumer proxy and Mobile direct-link mutation against Backend role, tenant, store and record ownership. Deny by default; Laravel authorizes each protected request.
- Require explicit staff grants. During beta, delivery, branding and staff management are vendor-owner-only. Map platform-admin, tenant-admin, vendor-owner and staff semantics. Platform access to a private tenant needs justification and audit; no silent impersonation. Preserve CB-02’s separate narrow, audited exceptions.
- Require persona eligibility at token issuance and at each sensitive resource. Preserve existing Backend/Vendor checks but prove complete route/action coverage.
- Use authorization code plus PKCE for required OAuth and never place tokens in redirects. Defer optional social login until after beta. Future social users require verified phone and applicable invitation, with no automatic account linking without explicit verification.
- Keep Mobile → Consumer → Backend for buyer flows. Consumer validates required tokens and envelopes but never creates identity or substitutes the Backend grant.

**Acceptance:** cross-role and cross-tenant tests prove deny-by-default on direct Backend calls and all clients; staff need explicit grants; delivery/branding/staff management require vendor-owner role; platform private-tenant access is justified/audited and not impersonation. CB-02 exceptions remain narrow. Required OAuth uses code+PKCE, checks state/nonce and denies replay; no token appears in redirects. Optional social login is unavailable in beta; future linking requires verified phone plus invite.

### CB-03E — integrated security readiness gate

**Owners:** all four repos, user/platform owner, CB-05 environment/provider owner. **Priority:** P0 release gate. **Dependencies:** CB-03A–D and authorized CB-05 evidence. CB-10 invite proof is a related separate gate.

- Run focused auth, provider, role/tenant, session and log tests on exact candidate SHAs.
- Capture sanitized production configuration/denial evidence and deployed SHAs through authorized read-only access. Confirm provider, token TTL/revocation, logging redaction and least-privilege reviewer access without probing credentials or real user data.
- Document owner-led credential-incident response, progressive lockout escalation and sanitized investigation records. The user/platform owner owns incidents; agents detect/report/propose only and require explicit authorization before revocation/rotation. Keep reviewer-account instructions in authorized release process, not source or public Brain artifacts. Defer Play review until CB-04/CB-08 resumes.

**Acceptance:** all criteria map to synthetic tests and sanitized runtime evidence; secret scanners are mandatory in each app pre-commit/CI; no prohibited auth data is logged/exported; production isolation, OTP bounds, session policy/revocation, tenant/role denial and OAuth code+PKCE pass. The user/platform owner owns credential incidents. CB-07 remains gated on CB-03 and CB-10 acceptance.

## Cross-story dependencies

- **CB-01:** approved production/invitation/country decisions are policy inputs; runtime values remain unverified.
- **CB-02 / CB-02A:** CB-02B/C require fresh OTP, a server-visible state transition and session revocation. CB-03A/B/C must precede destructive deletion integration. No CB-03 shortcut may weaken the approved deletion OTP or SMS deadline.
- **CB-05:** sanitized hosted environment, provider, token and log/retention evidence is required for production readiness. Source-only tests do not replace it.
- **CB-10:** invite enforcement remains owned by CB-10; CB-03 supplies the production-safe auth/identity path and must not mark invite-only registration complete.
- **CB-07:** depends on separate CB-02, CB-03, CB-05 and CB-10 acceptance. CB-04/08 remain deferred.

## Implementation details and evidence to resolve before APPLY

1. **Progressive cooldown:** select escalation intervals after repeat 15-minute lockouts and the condition that triggers admin alerts.
2. **Sensitive-operation matrix:** review the operation list and fresh-OTP recheck window before implementation. The mandatory fresh OTP policy is approved and must not be weakened.
3. **New-device notification:** confirm notification channel/provider and the safe failure behavior; notifying on a new device is already approved.
4. **Authority mapping:** map the current platform-admin, tenant-admin, vendor-owner and staff roles to approved grants. Define acceptable justification and audit evidence for private platform-tenant access.
5. **CB-05 evidence owner:** assign who supplies sanitized production provider/environment, managed-secret, token, log-export and deployment evidence. Do not copy production values into Brain.

Credential-incident ownership is decided: the user/platform owner owns incidents; agents detect, report and propose only and require explicit authorization before any revocation or rotation. No secret value is included. Play reviewer-account policy remains deferred.

## Side effects and rollback

Removing a shared source bearer may surface callers that accidentally depend on it. Shorter token lifetimes and server logout may require client refresh/login UX and careful multi-device behavior. OTP limits can affect vendor signup/password recovery during provider delays. OAuth changes can break existing deep links. Tenant checks may reveal previously permissive actions. Rollback must never restore exposed credential literals, unsafe logging, production OTP bypasses or tokens already revoked; migrate clients compatibly and preserve server-side denial defaults.

## Verification steps

- For each phase: review exact touched paths, run declared focused tests/type/lint checks, inspect logs from synthetic identities, and run envelope/React-key audits when routes or UI change.
- Prove production environment matrices and deployed configuration without exposing secret values; capture only sanitized outcomes.
- Verify identity separation, route permissions, token lifetime/revocation and OAuth exchange from each appropriate native/web boundary.
- At CB-03E, reconcile source/deployed refs, attach test outputs and sanitized runtime evidence, confirm no real credentials were exercised, then stop at the Verification Gate.

No tests, implementation, credential handling, provider action, live probe, deploy or Play work was done while preparing this plan.
