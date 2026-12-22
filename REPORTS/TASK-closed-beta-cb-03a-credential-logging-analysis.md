# CB-03A credential containment and logging safety — analysis

## Problem statement

CB-03A is the first P0 slice under CB-03. It must remove hardcoded credential material from current application source, establish secret scanning at pre-commit and CI across all four applications, and prevent sensitive data from entering logs or leaving an application. The agreed 90-day application-log retention and separate six-year admin-audit retention also need a verifiable owner and configuration. This is a read-only source review and planning record; it does not authorize credential access, validity checks, rotation/revocation, live log inspection, production access, or application edits.

## Confirmed facts and evidence limits

The roots were resolved through Brain’s workspace resolver immediately before inspection. Each worktree was clean on local `release-next`; these are source snapshots, not fresh remote or deployed evidence.

| Repository | Local `release-next` SHA | CB-03A evidence inspected |
|---|---|---|
| Backend | `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | Auth controllers, user-header logging, OAuth and SMS provider logging, logging configuration, tracked automation paths |
| Vendor | `94bb51bf1e1f68663b873d620203815cf448cf22` | Session cookie helpers, auth-user/session diagnostics, tracked automation paths |
| Consumer | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | Axios auth defaults, auth callback and API route logging, tracked automation paths |
| Mobile | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | Auth boot/session and order diagnostics, Sentry boot integration, tracked automation paths |

No secret values, credential contents, OTPs or user data are recorded here. Static inspection cannot establish whether credential-shaped source values are valid, owned, deployed, accessed, or present in historical logs. No credentials, logs, providers, deployed systems, or external services were accessed. No scanner was run against credentials and no application tests were run.

## User-approved CB-03A decisions

These six decisions are approved policy. They do not prove implementation, provider feasibility or historical exposure status.

1. **Gitleaks and required gates:** use Gitleaks across Brain, Backend, Vendor, Consumer and Mobile. Require local pre-commit scanning and GitHub Actions push/PR checks. Unresolved findings block merges. The user/platform owner approves any exception.
2. **Full-history and baselines:** plan an initial full-history scan of all five repositories. Potentially active credentials block release. Exclusions are limited to verified false positives, safe fixtures, remediated history or a specific owner-approved exception; each exclusion gets quarterly review. Keep sanitized finding/decision/closure tracking in Brain only. Any history rewrite requires separate explicit approval.
3. **Shared event schema:** use a structured allowlist across the four apps with timestamp, app, environment, event, severity, method, status, route template, correlation ID, duration and reason codes. Pseudonymize user/tenant/store IDs; mask or pseudonymize IP; minimize device data. Exclude PII, addresses/GPS, secrets, auth headers/cookies, full URLs/query strings, financial details, raw bodies and unsanitized errors, including debug. Redact centrally before export. Any field change requires security review and owner approval.
4. **Retention and provider ownership:** Laravel Cloud/Vercel operational logs are retained for at most 90 days (shorter is allowed); dedicated protected security events for 90 days; separate admin/deletion audits for six years. The owner approves providers and verifies retention/access quarterly. Never store raw logs in Brain.
5. **Elevated production logging:** off by default; 30 minutes is the default approved window and two hours the maximum per approval. The owner explicitly approves each activation/extension. Require auto-expiry, justification, narrow scope and audit; retain the same redaction; debug logs expire within seven days; `APP_DEBUG` stays off. Provider feasibility remains to be evidenced.
6. **Credential remediation:** owner-authorized revocation/rotation comes first. Invalidated historical credentials may remain if the owner confirms no residual risk. History rewriting needs separate explicit approval and a recovery plan. Sensitive-personal-data exposure receives mandatory incident assessment. Rescan and verify every remediation. Track finding, owner, decision and closure evidence in a sanitized Brain remediation register.

## Confirmed source findings

### Backend

- `Modules/AuthManagement/app/Http/Controllers/CredentialsLoginController.php:25` logs submitted credential fields after excluding only the password field. A separate commented credential override is documented in the parent CB-03 analysis; its content and validity remain undisclosed and unverified.
- `Modules/AuthManagement/app/Http/Controllers/OAuthLoginController.php:31,44` logs request fields and the response object. The logging contract is not an allowlisted sanitized event.
- `Modules/AuthManagement/app/Http/Controllers/UserController.php:23` and `Modules/AuthManagement/app/Http/Controllers/Vendor/ShowVendorUserController.php:27` log all request headers.
- `Modules/Core/app/Services/SmsVerification/SparrowSmsVerificationService.php:50,59,68,83,99` logs exception/provider details and response-related fields. Provider payload sensitivity and deployed sink behavior need a safe synthetic test.
- `config/logging.php` defines the application logging setup; no source evidence inspected establishes export-time redaction, a 90-day sink TTL, or the six-year admin-audit separation.

### Vendor

- `src/modules/auth/data/lib/auth-lib.ts:28,32,43,47` logs decoded session payloads and token-bearing fields on diagnostic branches.
- `src/modules/auth/data/auth-service.ts:11,16` logs the user identifier and the auth-user object; the schema includes an auth token as noted in the parent CB-03 analysis.
- No shared redaction boundary or tracked secret-scanning workflow/script was found in the inspected tracked paths.

### Consumer

- `src/modules/core/utils/axios.util.ts:4-11` contains a credential-shaped authorization default in tracked source. It is not quoted here, has not been used or validated, and must be treated as suspected exposure pending owner-led investigation.
- Consumer API route diagnostics include request-body, address, response and error-boundary logging; representative anchors are `src/app/api/v1/consumers/addresses/[uuid]/route.ts:26`, `addresses/route.ts:27,66`, `search/product/route.ts:40`, and delivery-quote routes `:43,48`. These require an explicit safe-field policy and synthetic leakage tests.
- `src/app/api/v1/auth/callback/route.ts:17-19` transports a Backend bearer into a custom-scheme redirect query. The parent CB-03 plan owns replacing this flow with required OAuth code+PKCE; CB-03A must ensure auth material is never logged or exported during the transition.

### Mobile

- Auth boot and order actions contain `console` diagnostics (`modules/auth/boot/tokenTask.ts:10`, `modules/order/actions/actionPlaceOrder.ts:20-45`). The inspected order path logs token-presence metadata rather than a token value in the selected lines; broader request/error paths still need synthetic PII/token leakage tests before acceptance.
- `modules/core/boot/sentryTask.ts` integrates Sentry. Whether production logging/export is enabled, what is scrubbed, and provider retention are not established by source review.
- No tracked secret-scanning configuration/workflow was found. The repository has a commit-message hook, which is not a secret scanner.

## Secret scanning and retention findings

Across the four inspected application repositories, no tracked Gitleaks configuration/script or secret-scanning CI workflow was found. Existing GitHub workflows and commit hooks do not establish the approved mandatory coverage. Brain’s current scanner configuration was not part of the four-sibling source review. This is a source-path finding, not proof that a host-level scanner is absent. The approved target now explicitly covers Brain plus all four applications, local pre-commit scans and GitHub Actions on push/PR, with unresolved findings blocking merge.

The approved schema and retention periods are recorded above. Current source does not prove that any hosted logging provider enforces central pre-export redaction, the operational/security-event 90-day limits, the six-year admin/deletion audit separation, or temporary-debug expiry. CB-05 must provide sanitized provider, export, access, retention, debug and deployment evidence before any hosted readiness claim.

## Incident ownership and handling boundary

The user/platform owner owns credential incidents. Agents may detect, report and propose; they must not read/use/test a credential, revoke or rotate it, contact a provider, alter an account, or claim an incident resolved without explicit authorization. Suspected exposure remains treated as compromised pending owner-led investigation. Confirmed incident notes use sanitized evidence only. Removing a value from the current tree does not remove it from Git history; any history remediation or credential revocation/rotation requires a separately authorized owner decision.

## Root cause analysis

Each app currently emits diagnostics at its own boundary without a shared safe-event contract. Backend request/provider logs, Vendor session object logs and Consumer route diagnostics can serialize broad objects. Consumer also has a credential-shaped default in source. No tracked mandatory scanner gate or source-backed cross-app redaction/retention proof was found. Ownership between application code, CI, and hosted log providers therefore remains incomplete.

## Affected modules

- Backend AuthManagement controllers, SMS services and application logging/export configuration.
- Vendor auth/session utilities and diagnostic logging.
- Consumer auth transport, callback and API route diagnostics.
- Mobile auth boot, order actions and Sentry/export configuration.
- Each application’s pre-commit and CI pipeline; CB-05’s hosted logging/provider evidence.

## Scope and dependencies

- CB-03 owns credential-safe source and logs. CB-03A must precede CB-03B–D implementation that depends on trustworthy diagnostics.
- CB-03B owns OTP/production bypass enforcement; CB-03A covers only safe representation and redaction of OTP/provider data in logs.
- CB-03C owns session lifetime/revocation; CB-03A covers token/cookie redaction and safe session diagnostics.
- CB-03D owns route/tenant/OAuth authorization; CB-03A ensures logs and exports do not expose auth material while D changes boundaries.
- CB-05 owns sanitized hosted provider, debug, export and retention evidence. CB-02/02A privacy rules additionally prohibit PII logging and require their separately defined six-year admin audit.
- CB-10 remains the invitation owner. No invite behavior is claimed by this slice.

## Remaining implementation and evidence questions

1. Determine whether Laravel Cloud, Vercel and the Mobile telemetry provider can meet the approved redaction-before-export, TTL, access and debug-expiry requirements. Report infeasibility for owner decision before implementation.
2. Define the central redaction enforcement point and app integration details while preserving the approved allowlisted schema and field-change approval.
3. Identify the owner/operator for Gitleaks configuration, required GitHub Actions checks, narrow exception approvals and quarterly baseline review in each repository.
4. Define the sanitized Brain remediation-register format and access/retention, without storing raw logs, secret values or direct personal data.
5. Assign the CB-05 evidence owner and collect sanitized proof of provider, retention, access, debug and deployment controls. Hosted behavior remains unknown.

## Verification strategy

At a later APPLY slice, plan Gitleaks scans over the full histories of all five repositories and run only approved synthetic sentinels for detection tests. Prove local pre-commit plus required GitHub Actions push/PR enforcement, merge blocking for unresolved findings, safe sanitized scanner output and quarterly-reviewed owner-approved baselines. Capture logs for synthetic events and assert the exact shared allowlist schema, pseudonymization/minimization and central redaction before export, including exceptions and provider failures. Verify Laravel Cloud/Vercel operational and protected security-event logs expire by 90 days maximum, the separate admin/deletion audit is retained six years, access is restricted and quarterly reviewed, and temporary debug expires within seven days while each activation has owner approval and a maximum two-hour window. Reconcile deployed SHAs and CB-05 evidence before runtime claims. Stop at the Verification Gate; no credential validity test or live log inspection is part of the plan.

No application implementation or tests were run. No credential values or raw logs were accessed or recorded.
