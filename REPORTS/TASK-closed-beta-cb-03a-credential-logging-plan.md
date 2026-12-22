# CB-03A credential containment and logging safety — plan

## Problem statement

Implement the approved CB-03A policy across Backend, Vendor, Consumer and Mobile: remove hardcoded credentials, scan secrets at pre-commit and CI, redact sensitive material before log export in every environment, and establish safe structured diagnostics. Preserve the 90-day application-log period separately from six-year admin/security audits. The paired [analysis](TASK-closed-beta-cb-03a-credential-logging-analysis.md) records current local source evidence and limits. This plan authorizes no implementation, credential access/testing, revocation/rotation, provider contact, production access or deployment.

## Confirmed facts and assumptions

Use the four local `release-next` source baselines and evidence limits in the paired analysis. The planned scanner, safe event schemas, CI enforcement details and hosted log configuration are not selected or proven. The user/platform owner owns credential incidents; agents detect, report and propose only. Explicit authorization is required before credential revocation/rotation or any history remediation. Suspected exposures remain compromised pending investigation.

## User-approved CB-03A policy

- Use Gitleaks in Brain, Backend, Vendor, Consumer and Mobile, with mandatory local pre-commit and GitHub Actions push/PR checks. Unresolved findings block merge; the user alone approves exclusions during beta.
- Plan an initial full-history scan of all five repositories. Active credentials block release. Baselines may exclude only verified false positives, safe fixtures, remediated history or a specific user-approved exception, with mandatory expiry and quarterly review. Store only sanitized remediation records in Brain. History rewriting needs separate explicit approval.
- Four-app logs use the shared structured allowlist: timestamp, app, environment, event, severity, method, status, route template, correlation ID, duration and reason codes. Pseudonymize user/tenant/store IDs; mask or pseudonymize IP; minimize device data. Exclude PII, address/GPS, secrets, auth headers/cookies, full URLs/query, financial details, raw bodies and unsanitized errors, including debug. Central redaction occurs before export; field changes need security review and owner approval.
- Laravel Cloud/Vercel operational logs: 90 days maximum, shorter allowed. Dedicated protected security events: 90 days. Separate admin/deletion audits: six years. The owner approves providers and reviews retention/access quarterly. Raw logs never enter Brain.
- Elevated production logging is off by default. Owner explicitly approves activation and each extension; default window 30 minutes, maximum two hours per approval. Require justification, narrow scope, audit and automatic expiry; keep redaction active; debug logs expire within seven days; `APP_DEBUG` stays off. Provider feasibility must be confirmed.
- Owner-authorized revocation/rotation is first. Invalidated historical credentials may remain if the owner confirms no residual risk. History rewriting requires separate explicit approval and a recovery plan. Suspected sensitive-personal-data exposure requires incident assessment. Rescan and verify every remediation; track finding, owner, decision and closure evidence in a sanitized Brain register.

These are policy decisions, not technical or provider proof. No scan, credential action, implementation, provider check or production verification occurred while preparing this plan.

## Scope

- Remove hardcoded credentials from source and comments; use managed secrets.
- Provide automated secret scanning across all four apps at pre-commit and mandatory CI.
- Replace broad auth/provider/session/request logging with sanitized structured events; redact before export in all environments.
- Add synthetic leakage tests for tokens, cookies, auth headers, passwords, OTPs, provider responses and PII.
- Verify 90-day application-log retention and a separate restricted six-year admin/security audit. Elevated production debugging requires owner approval, audit and automatic expiry, and cannot disable redaction.

Out of scope: validating or using any suspected credential, rotating/revoking secrets, rewriting repository history, inspecting live logs, changing hosted configuration, changing the approved six-year audit policy, CB-03B OTP enforcement, CB-03C session policy, CB-03D authorization/OAuth behavior, CB-10 invitations, Infra and deployments.

## Proposed implementation sequence

### CB-03A1 — owner-led incident assessment and source containment

**Owners:** user/platform owner for incident decisions; relevant credential owners and Backend/Consumer maintainers for sanitized findings and source repair. **Priority:** P0. **Dependencies:** explicit authorization for any credential revocation/rotation or history remediation.

- Treat suspected values as compromised pending investigation. The user/platform owner assesses whether they may still be active and authorizes revocation/rotation first. Agents never test or reveal them. Assess whether sensitive personal data may have been exposed and record the owner’s sanitized incident decision.
- Remove credential literals from current source and comments, replace them with managed secret references, and make missing configuration fail safely. Re-scan and verify each remediation. Document only sanitized evidence in Brain’s remediation register.
- Historical values invalidated by authorized owner action may remain if the owner confirms there is no residual risk. Any history rewrite requires separate explicit approval and a recovery plan; do not rewrite history as ordinary source cleanup.

**Acceptance:** no hardcoded credential remains in current source, comments, build artifacts or generated docs; managed secret references are used and missing config fails safely. Owner-led assessment covers potentially active values and sensitive personal data. Any credential revocation/rotation is owner-authorized and precedes reliance on the replacement. Re-scans verify each fix; Brain records only sanitized finding, owner, decision and closure evidence. History rewriting has its own explicit approval and recovery plan.

### CB-03A2 — Gitleaks full-history scan and mandatory gates

**Owners:** Brain, Backend, Vendor, Consumer and Mobile maintainers; repository/CI owners for enforcement; user/platform owner for exceptions. **Priority:** P0. **Dependencies:** A1 owner incident decisions; reviewed Gitleaks policy and sanitized output behavior.

- Follow the detailed [CB-03A2 Gitleaks analysis](TASK-closed-beta-cb-03a2-gitleaks-analysis.md) and [implementation plan](TASK-closed-beta-cb-03a2-gitleaks-plan.md). Brain is the canonical policy/config-template home; all five repositories have independently executable configs with exact approved-version parity. Cover every branch and full history.
- Require local pre-commit and GitHub Actions push/PR scans. Scanner version mismatch, finding, execution failure, sanitization failure, missing check or failed required status blocks promotion. Post-push scanning does not prevent a direct feature push that has already advanced its ref; green checks are mandatory before controlled feature-to-story delivery.
- Application `release-next` and production are PR-only with required checks and no direct pushes. GitHub protections require separate explicit owner authorization and capability verification first; until then, the policy is approved but not technically enforced and application release/production promotion is blocked. Brain direct `main` pushes remain allowed during beta. All unmerged features, including CB-03A1, must pass before promotion.
- Only the user may approve exclusions during beta. Keep narrow allowed exceptions in a centralized sanitized Brain register, with random non-secret-derived unique IDs, mandatory expiry and quarterly review. Agents cannot approve or broaden. Raw findings stay only in a restricted authorized review location, never as Brain metadata, artifacts or detailed automated PR comments; execution and sanitization failures remain distinct from a completed scan with a finding.

**Acceptance:** all-branch/full-history evidence exists for all five repos without exposing values; synthetic tests prove exact local/CI version parity, positive detection, clean pass, failure and sanitization behavior; required push/PR checks pass only when clean; application release/production protections are separately owner-authorized and verified before any promotion; user-approved baselines are narrow, unexpired and quarterly reviewed in Brain; no raw findings appear in logs/artifacts/comments. No scan or protection change is authorized in this documentation task.

### CB-03A3 — shared safe-event schema and central redaction

**Owners:** Backend, Vendor, Consumer, Mobile; user/platform owner approves schema changes. **Priority:** P0. **Dependencies:** CB-05 identifies export/sink owners and feasible central redaction points.

- Replace broad request/response/session/provider/user serialization with the approved fields only: timestamp, app, environment, event, severity, method, status, route template, correlation ID, duration and reason codes.
- Pseudonymize user, tenant and store IDs; mask or pseudonymize IP; minimize device data. Exclude direct or indirect PII, addresses/GPS, secrets, auth headers/cookies, full URLs/query strings, financial details, raw bodies and unsanitized errors even in debug.
- Apply central redaction before export in every environment and test at the final pre-export boundary. Any event-field change requires security review and owner approval.

**Acceptance:** synthetic logs contain only the exact approved schema with required pseudonymization/minimization; prohibited fields are absent before export on success, errors, provider timeout and debug paths; no raw request config/session object is emitted; event-schema changes have security review and owner approval. No raw logs are copied to Brain.

### CB-03A4 — provider retention and temporary production debugging

**Owners:** user/platform owner; Laravel Cloud/Vercel and Mobile telemetry provider owners; CB-05 evidence owner. **Priority:** P0. **Dependencies:** CB-05 sanitized provider/export/access evidence and central-redaction proof.

- Keep Laravel Cloud/Vercel operational logs at 90 days maximum; shorter retention is acceptable. Keep dedicated protected security events for 90 days and separate admin/deletion audits for six years.
- Require owner provider approval and quarterly verification of retention/access. Confirm Mobile telemetry provider feasibility before release; do not assume it follows Laravel Cloud or Vercel controls.
- Keep elevated production logging off by default and `APP_DEBUG` off. Each activation and extension requires explicit owner approval, justification, narrow scope and audit. Default window is 30 minutes; two hours is the maximum per approval. Auto-expire; apply unchanged redaction; debug logs expire within seven days.

**Acceptance:** sanitized provider evidence proves each log class’s retention, restricted access, redaction and deletion/expiry; owner/provider and quarterly review responsibilities are recorded. Debug starts disabled, requires per-activation/extension owner approval, enforces duration/scope/audit, cannot disable redaction, leaves `APP_DEBUG` off and expires debug logs within seven days. Provider limitations are reported before launch, not waived by local tests.

### CB-03A5 — integrated slice verification

**Owners:** all five repository owners and CB-05 evidence owner. **Priority:** P0. **Dependencies:** A1–A4.

- Reconcile exact source and deployed SHAs. Run focused Gitleaks, redaction, retention and debug-expiry verification using synthetic inputs only.
- Assess every finding and sensitive-personal-data incident under owner authority. Rescan each remediation. Review output for accidental value exposure; record only sanitized finding/owner/decision/closure evidence in Brain.
- Capture sanitized provider evidence and required quarterly ownership in the Verification record.
- Stop at the Verification Gate; CB-03B–D remain separate slices.

**Acceptance:** all six approved CB-03A decisions map to passing synthetic checks and sanitized provider evidence; full-history scan completed for five repos, Gitleaks gates required on local pre-commit and Actions push/PR, unresolved findings block merge, and approved baselines have quarterly review. Owner incident decisions, any sensitive-personal-data assessment and each sanitized remediation are recorded. No live credential or customer record is exercised.

## Side effects and rollback

Removing shared credential defaults may expose callers that depended on them; managed configuration must be ready before a rollout. Logging reduction can make diagnostics less useful, so preserve the approved correlation ID and reason codes. Gitleaks false positives can interrupt merges; only the approved narrow baseline categories and owner exceptions are allowed, with quarterly reviews. Redaction mistakes or provider retention mismatch can remain undetected without pre-export capture and CB-05 evidence. Rollback must never restore credential literals, broad logging, disabled redaction or a bypassed required check.

## Verification steps

- Review exact changed paths independently in each sibling and confirm no unrelated user changes are overwritten.
- Plan the initial Gitleaks full-history run for Brain plus all four apps; use only synthetic canaries in repeatable gate tests and verify sanitized output.
- Capture synthetic logs at the central pre-export boundary; assert the allowlist schema, pseudonymization/minimization, and absence of prohibited data across environments and error paths.
- Verify debug approval/duration/expiry and unchanged redaction; confirm 90-day operational and security logs, six-year admin/deletion audit, access controls and quarterly review using sanitized provider evidence.
- Confirm no secret values or raw logs appear in Brain reports, build artifacts or test output. Do not test credentials or inspect production logs.

## Dependencies and remaining decisions

- **CB-03B:** consumes the same safe diagnostic and redaction boundary for OTP enforcement.
- **CB-03C:** consumes safe session/token diagnostics; token/cookie values remain prohibited.
- **CB-03D:** consumes safe OAuth and authorization diagnostics.
- **CB-05:** must identify provider/export owners and provide authorized sanitized retention, debug, access and deployed-SHA evidence.
- **Remaining implementation/evidence details:** exact central redaction integration per app/provider; scanner gate owners and quarterly baseline-review operator; provider support for approved retention/debug settings (including Mobile telemetry); evidence owner for CB-05; and sanitized remediation-register fields/access. Gitleaks, allowlist, retention limits, approval windows, exception categories and owner incident authority are already decided and must not be reopened as unresolved policy.

No application implementation, tests, credential handling, live checks, provider action or deployment is authorized by this plan.
