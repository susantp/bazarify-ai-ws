# Closed beta readiness — master plan

## Problem statement

Prepare a controlled invited-vendor and buyer beta for Backend on Laravel Cloud, Vendor and Consumer BFF on Vercel, and Mobile on Android Google Play closed testing. This plan covers documentation and future delivery scope only. It does not authorize implementation, deployment, Play upload, user invitations, production probing, or external submissions.

Read the paired [analysis](TASK-closed-beta-readiness-analysis.md) for evidence, current release SHAs, historical test results, confirmed source gaps and deployment unknowns.

## Confirmed facts

- Current release baselines are Backend `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad`, Vendor `94bb51bf1e1f68663b873d620203815cf448cf22`, Consumer `a89c79dd1138d6353a82efaaa1672c4de32f73c6`, and Mobile `1abd4d51fdf94255d12ee3f493c40076dd19d2ba`.
- Backend is the business authority; Vendor is the seller/operator portal; Consumer is the BFF/proxy; Mobile is the native buyer UI.
- Historical source/test/simulator evidence exists for tenant isolation, vendor readiness and authoring, server-owned delivery/fee rules, COD checkout, and order tracking. It is not proof of live hosted deployments.
- COD is the only documented operational collection/refund method.
- Mobile deletion/privacy source is incomplete; Vendor/Backend development verification controls need deployed isolation evidence; the EAS production submit profile currently points at Play production.
- No source tests were run for this planning task. No deployment, production, Play Console, database, or live user state was checked.

## Agreed beta scope

The following seven decisions were approved by the user on 2026-12-17. They set product scope; they do **not** prove that current code or deployments implement/enforce it. CB-01 is complete as a planning and operating-decision record. Evidence and operational setup assigned below remain separate mandatory gates and are not marked passed.

1. **Location and money:** Nepal, retaining the `ne` dynamic selector; Kathmandu only; NPR; `Asia/Kathmandu`. Vendor-defined delivery coverage is limited to Kathmandu. Verify `ne` versus the `NP` value used by delivery rules, actual city enforcement, and the admin permissions needed for vendors to manage coverage.
2. **Environment and release baseline:** production with invite controls for both vendors and buyers. Backend/Laravel Cloud, Vendor and Consumer BFF/Vercel, and Mobile/Android Play closed testing. `release-next` is the intended source branch for all four repositories; actual deployed SHAs are unknown.
3. **Participants and products:** 2–3 invited vendors, exactly one beta store per vendor, and 20–30 invited buyers. Support the existing 1,193-product backup catalogue and vendor-created products. Vendors manage their product pricing and stock. This decision does not authorize importing the backup catalogue or resuming any `pgdata.tar.gz` work.
4. **Fulfillment and money collection:** vendors handle delivery, COD collection and refunds. Cancellation is permitted until dispatch. Returns are limited to damaged, incorrect or defective items. No platform commission during beta.
5. **Support and privacy:** before launch, provision `support@bazarify.com`, `privacy@bazarify.com`, and a dedicated WhatsApp Business number. These are planned contacts, not yet provisioned. The user is personally accountable; Bazarify is responsible for privacy/retention operations; vendors are responsible for their own accounting. The operational retention schedule, subject to applicable legal obligations, is: necessary transaction/order, invoice/financial, refund and COD reconciliation records — six years from the end of the relevant fiscal year; anonymize deleted-account personal information within 30 days; delete saved addresses on account deletion; abandoned carts — 30 days; app/access logs — 90 days; support conversations — 12 months; rolling backups — 30 days. Preserve records and exceptions required for disputes, investigations and legal holds. Before launch, review the schedule and each retained record category against applicable law and accounting duties; this plan does not claim legal compliance.
6. **Android testing:** the user manages Play Console, signing and releases. Google Play closed testing is for the invited 20–30 buyers; no direct APK distribution. The user reports an existing personal Play account created after November 13, 2023 and identity verification complete, with no Bazarify app entry yet; this has not been independently verified. Defer CB-04, CB-08 and Play-specific release work for now. Preserve them as later distribution gates; Mobile buyer functionality and privacy remain in scope.
7. **Features and brand:** preserve Bazarify marketplace branding and include vendor-customizable store branding. Include vendor onboarding, tenant isolation, catalogue/inventory, discovery/search, cart/checkout, configurable delivery, COD, order tracking/fulfillment, deletion/privacy, and invite-only access. Defer online payments, iOS distribution, public registration, platform commissions, coupons/promotions, loyalty/rewards, advanced analytics, multi-store participation, automated returns/refunds, and in-app support chat.

## Assigned follow-up evidence and operational gates

- **CB-02 (Backend, Vendor, Consumer, Mobile):** translate the approved retention schedule into deletion, anonymization, access-revocation, exception, backup-expiry and restore behavior; review privacy/legal text against applicable Nepal and platform obligations. Required contact details must be provisioned before launch; user is personally accountable, and Bazarify owns the operational privacy process. No compliance claim until the documented review and evidence pass.
- **CB-05 (Backend, Vendor, Consumer):** capture actual Laravel Cloud/Vercel deployment SHAs, reconcile them with intended `release-next` sources, and verify hosted configuration/rollback. The approved source refs are not deployment evidence.
- **CB-06/CB-07 (Backend, Vendor, all app surfaces):** verify `ne` versus `NP`, Kathmandu-only rejection, effective delivery policy and vendor role permissions; prove seller/store and catalogue scope. These approved decisions are not yet enforced evidence.
- **CB-10 (Backend, Vendor, Consumer, Mobile):** prove invite-only access for vendor and buyer paths in production, including direct API paths.
- **CB-04/CB-08 (Mobile and user/release owner; deferred):** later verify the reported Play account details, EAS profiles, signing, closed-track configuration, policies and tester access before any Play release. No Play-specific release work is authorized in this phase.
- **CB-09 (user/release owner):** provision the planned support email addresses and dedicated WhatsApp Business number, confirm reachability, and publish them only after provisioning.
- The backup catalogue is in scope, but its import is not authorized. A separate explicit approval is required before loading data; until then, do not represent the backup products as present in beta.
- Store branding Slice C remains planned in the existing configurable-branding plan; it must be delivered and verified before claiming vendor-customizable store branding is available.

## Story map

Stories are independently deliverable, have stable IDs, and should each use the owning repository’s normal branch and Verification Gate. A later implementation task must re-resolve repository roots and reconcile branches before work. `Evidence required` means the Verification Gate artifact expected for that story.

### CB-01 — Freeze beta scope and operating contract

- **Priority:** P0 prerequisite
- **Owner:** Product/release owner; Brain records the accepted decisions
- **Dependencies:** None
- **Scope:** Define invite cohort, geography, environment, COD-only terms, catalogue target, support and escalation, refund/cancellation procedure, privacy owner, and Play account path. Identify excluded capabilities.
- **Acceptance criteria:** The seven agreed decisions and follow-up ownership/gates above are recorded. User reports and unverified source/deployment evidence are distinguished. CB-01 closes as the planning/operating-decision record only; it does not pass CB-02/04/05/06/07/08/09/10 or any release gate.
- **Evidence required:** User-approved decision record, explicit owner/story/gate assignment for each pending item, and traceable links to this plan and relevant operational procedures.

### CB-02 — Implement account deletion and truthful privacy surfaces

- **Priority:** P0
- **Owners:** Backend, Consumer, Mobile, Vendor. Vendor-owner closure/transfer and staff membership cleanup are approved scope.
- **Dependencies:** CB-01 decision record, CB-03 identity/auth support and CB-05 hosted configuration evidence; Play integration is later CB-08 work.
- **Detailed planning:** [CB-02 analysis](TASK-closed-beta-cb-02-account-deletion-privacy-analysis.md), [CB-02 plan](TASK-closed-beta-cb-02-account-deletion-privacy-plan.md), [CB-02A data inventory/lifecycle contract](TASK-closed-beta-cb-02a-data-inventory-lifecycle-contract.md), and [CB-02A technical review](TASK-closed-beta-cb-02a-technical-review.md). They separate user-approved policy, confirmed local source evidence, technical blockers and proposed design; no implementation is claimed and prelaunch legal/accounting review remains required.
- **Scope:** Buyer self-service, vendor-owner deletion after platform-owner-approved transfer/closure, staff membership cleanup and controlled platform-admin process. Require authenticated in-app and external web intake, fresh registered-phone OTP even while logged in or during outages, explicit confirmation and throttling. During beta, inaccessible-phone recovery is manual and platform-owner-approved, with account ownership checks, replacement-phone OTP verification and an audit; never bypass deletion OTP. Block final confirmation until active orders/refunds/disputes and owner/last-admin duties resolve. Vendor transfers require both parties’ fresh OTP; enforce one store per vendor. Final confirmation suspends access/revokes sessions and starts a reversible seven-day grace; cancellation requires fresh OTP. After grace run irreversible processing and anonymize by day 30. Informational SMS retries at 5m/30m/2h/24h; failure does not block confirmed deletion/cancellation or extend the deadline, and sending stops before phone removal. Preserve necessary order/invoice IDs, product/SKU/quantity, price/discount/total, taxes/fees, payment/COD status, refunds, timestamps/fulfillment and required vendor IDs for six years; remove buyer/recipient identity and destinations, sever account links, use “Deleted customer,” and never reattach history. Keep a six-year restricted append-only admin audit and a separate protected replay register. Run hourly checks and day-14 warning/day-21 high/day-27 critical escalation; review a day-30 miss as an incident. Use admin email for exhaustion and email plus WhatsApp for critical alerts; include a restricted status/retry dashboard in initial scope. Isolate restores until deletion replay is verified; backups roll for 30 days. Quarterly restore/replay tests remain policy only. No Play distribution work is included.
- **Acceptance criteria:** All four account classes follow role-specific blockers; only fresh OTP plus explicit final confirmation after blockers starts grace; beta phone recovery requires platform-owner approval, ownership proof, verified replacement-phone OTP and audit with no automated bypass. Both transfer parties complete fresh OTP and one-store-per-vendor/last-admin rules hold. Suspended accounts have no usable session/token; fresh-OTP cancellation within seven days restores only unexpired data. After grace, remove/anonymize required personal data by 30 days from final confirmation; preserve only approved financial/vendor fields; sever buyer links and never reattach history. Informational SMS retries at 5m/30m/2h/24h, never block confirmed state/deadline, alert on exhaustion and stop before phone removal. Hourly processing, day-14/21/27 escalation and day-30 incident review work. Six-year restricted append-only admin audit excludes direct personal details, OTPs/secrets, corrects by new entries and audits all specified admin actions; a separate minimal protected deletion register drives isolated restore replay. Authorized dashboard retry/resume and email/critical WhatsApp alerts are audited and contain no PII. Legal/accounting approval, provider evidence, restore proof and truthful public/mobile status are mandatory before launch; no behavior is claimed implemented.
- **Evidence required:** Synthetic Backend tests for role/blocker/state/OTP/manual phone recovery/grace/cancel/anonymization; Consumer public-route and envelope/schema tests; native Mobile flow; Vendor transfer/two-party OTP/one-store/membership/last-admin tests; signed field-level records matrix; synthetic DB/Redis/object-store/notification tests; exact SMS retry/exhaustion evidence; hourly and day-14/21/27/day-30 monitoring proof; restricted dashboard/access and append-only audit assertions; separate deletion-register/isolated restore replay; no-PII log proof; provider retention/deletion evidence; accessible policy links; user/platform-owner and legal/accounting sign-off; quarterly restore/replay evidence when performed. No real account deletion or Play submission during testing.

### CB-03 — Make verification auth safe for hosted environments

- **Priority:** P0
- **Owners:** Backend, Vendor, Consumer, Mobile; user/platform owner and CB-05 environment/provider owner for operational evidence.
- **Dependencies:** CB-01 production environment decision; CB-02/CB-02A fresh-OTP and session-revocation contract; CB-05 sanitized provider/deployment evidence. CB-10 separately owns invite enforcement and depends on the production-safe auth path.
- **Detailed planning:** [CB-03 authentication/security analysis](TASK-closed-beta-cb-03-auth-security-analysis.md) and [CB-03 hardening plan](TASK-closed-beta-cb-03-auth-security-plan.md). Its first slice is detailed in the [CB-03A credential/logging analysis](TASK-closed-beta-cb-03a-credential-logging-analysis.md) and [CB-03A plan](TASK-closed-beta-cb-03a-credential-logging-plan.md); [CB-03A2 Gitleaks analysis](TASK-closed-beta-cb-03a2-gitleaks-analysis.md) and [implementation plan](TASK-closed-beta-cb-03a2-gitleaks-plan.md) specify the five-repository scanner and promotion gates. These record local-source findings and approved targets; they do not establish live credential validity, scanner installation, branch protection or deployed safety.
- **Scope:** Apply the detailed CB-03A credential, scanner, logging, retention and temporary-debug policy in its linked analysis/plan; CB-03B–D retain OTP, session and authorization/OAuth requirements. Gitleaks uses a Brain canonical policy/config template plus independent executable configs in all four apps, one exact version locally/CI, full-branch scanning and sanitized output. Local pre-commit and Actions push/PR checks block promotion on findings, mismatches, execution or sanitization failure. Only the user approves narrow exclusions; sanitized Brain register entries have random opaque IDs, mandatory expiry and quarterly review. Feature pushes are allowed, story delivery requires green checks, application `release-next`/production are PR-only after separately authorized and verified GitHub protection, and Brain direct `main` pushes remain allowed during beta. These are planned controls until implemented and evidenced. Use the approved four-app structured event allowlist, pseudonymized/minimized identifiers, central redaction before export and strict field exclusions in every environment. Operational and dedicated protected security logs expire by 90 days maximum; admin/deletion audits remain separate for six years. Production debug stays off by default under the approved owner approval, two-hour cap, automatic expiry and seven-day log limit. Credential incidents, sensitive-personal-data assessment and history remediation follow the user/platform-owner authorization rules.
- **Acceptance criteria:** CB-03A all-branch scan, exact-version parity, redaction, retention and debug gates pass as detailed in its child plan, with sanitized CB-05 provider evidence; no active/unresolved credential finding passes merge/release without owner decision, all remediation is rescanned, and no raw findings/logs appear in Brain or CI artifacts/comments. Required application release/production protection is separately authorized and verified before promotion; feature-to-story delivery requires green checks. Also, production rejects local OTP and test-persona bypasses; approved OTP and session policies pass synthetic tests; all protected resources enforce Laravel role/tenant ownership; required OAuth uses code+PKCE with no token in URL/log/cache; and CB-10 invite enforcement remains separately accepted. User/platform-owner authority and the explicit revocation/rotation rule remain in force.
- **Evidence required:** planned full-history Gitleaks results across every branch in all five repos; sanitized exact-version pre-commit/Actions gate evidence and reviewed, unexpired quarterly baselines in the Brain register; synthetic schema/redaction leakage tests at central export boundary; separately authorized and verified private-repository branch protection/required checks; sanitized provider retention/access/debug evidence; owner-approved credential and sensitive-personal-data decisions and remediation register entries; plus the route/config, OTP, session, role/tenant and OAuth tests, source/deployment SHA reconciliation and CB-05 evidence. Play reviewer-account work remains deferred with CB-04/CB-08.

### CB-04 — Add a safe Android closed-test build/submission path

- **Priority:** P1, **deferred by user decision; not authorized in this phase**
- **Owner:** Mobile
- **Dependencies:** CB-01; can proceed in parallel with CB-02/CB-03
- **Scope:** Inspect the current EAS profiles and configure an explicit Google Play closed-test submission path controlled by the user. No direct APK distribution. Separate closed testing from production. Verify package/version source, API origin, target API, signing and Maps key restrictions.
- **Acceptance criteria:** A release-candidate AAB is built from the agreed Mobile `release-next` source and intended deployed API configuration; package identity is correct; version code is unique/monotonic; target API is 36+; the signing identity is understood; the chosen profile targets Google Play closed testing, not production. No APK is distributed directly to beta buyers.
- **Evidence required:** Sanitized EAS build metadata, AAB manifest/API inspection, package/version/signing fingerprint reconciliation, profile review, and a dry-run or non-releasing track selection check. No production submission.

### CB-05 — Verify hosted deployment configuration and readiness

- **Priority:** P1
- **Owners:** Backend, Vendor, Consumer
- **Dependencies:** CB-01, CB-03, CB-10
- **Scope:** Verify production Laravel Cloud and both Vercel deployments, origins, auth/session cookies, OTP provider, storage, queues/workers, onboarding bootstrap, diagnostics, invite controls and rollback. Intended source branch is `release-next` in each repository.
- **Acceptance criteria:** Backend, Vendor and Consumer deployed SHAs are captured and reconciled against the intended release refs; the Backend onboarding bootstrap completes before traffic; import/object storage and async workers are configured where needed; Vendor/Consumer target the intended Backend; invite controls cover vendor and buyer paths; sensitive debug routes are unavailable; no secret is exposed; rollback instructions identify last known-good deployments. Actual deployed SHAs remain unknown until this story is verified.
- **Evidence required:** Provider deployment IDs/SHAs, sanitized environment checklist, health and representative non-mutating API evidence, worker/storage readiness evidence, and rollback rehearsal or documented reversible path. Use only explicitly authorized provider access.

### CB-06 — Prepare vendors, catalogue, inventory and delivery operations

- **Priority:** P1
- **Owners:** Backend, Vendor
- **Dependencies:** CB-01, CB-05
- **Scope:** Onboard 2–3 invited vendors with exactly one beta store each; vendor-created products are supported and vendors control their prices/stock. Support the 1,193-product backup catalogue as a separate source without importing it under this authorization. Set store delivery coverage to Kathmandu only, configure `Asia/Kathmandu`, and document vendor-run fulfillment, COD collection/refunds, cancellation-until-dispatch and allowed return reasons. No platform commission.
- **Acceptance criteria:** Each invited vendor is mapped to one active, authorized, category-ready and discoverable store; vendor-created products have valid ownership, price, stock and sellability; both backup and vendor-created catalogue paths are supported in code/tests, while backup records are not loaded without CB-11 approval; each effective store policy is limited to Kathmandu and rejects other cities; the `ne`/`NP` mapping is proven; the authorized vendor role can edit only its intended coverage; quote/promise is in NPR and `Asia/Kathmandu`; order totals have no platform commission; seller operations match the approved COD/cancellation/return policy. Exact live policy values are not assumed.
- **Evidence required:** Vendor browser walkthrough; Backend role/tenant/store and coverage assertions for Kathmandu and out-of-city rejection; NPR quote/order assertions; product ownership/stock evidence for both authoring/import contracts; zero-commission reconciliation; operator sign-off. No backup data import or production data mutation without separate authorization.

### CB-07 — Verify the end-to-end invited buyer/vendor journey

- **Priority:** P1
- **Owners:** Backend, Vendor, Consumer, Mobile
- **Dependencies:** CB-02, CB-03, CB-05, CB-06, CB-10, CB-12; CB-11 data-path evidence if backup products are included in the live cohort.
- **Scope:** Verify vendor onboarding, tenant isolation, one-store-per-vendor scope, catalogue/inventory, search/discovery, address, cart/checkout, Kathmandu-only delivery, NPR/COD, order tracking/fulfillment and deletion/privacy on the intended production releases. Exercise invite-only vendor and buyer entry. Verify both vendor-created and backup catalogue code paths without loading backup data unless CB-11 is separately approved. Native functionality verification uses an approved non-Play build; Play-specific distribution remains deferred to CB-04/CB-08.
- **Acceptance criteria:** Only invited vendors/buyers can register/access beta capabilities; each beta vendor has one authorized store; buyers see sellable products and a current server quote only for Kathmandu; non-Kathmandu addresses are unavailable; NPR totals reconcile with inventory, allocation and saved delivery snapshot; commission is zero; stale quotes/stock and retry attempts cannot create duplicate orders; vendor actions remain tenant/store scoped; vendor fulfillment, COD, cancellation-until-dispatch and eligible returns follow policy; deletion requests anonymize personal data while retaining only approved transaction records; failures are visible and recoverable.
- **Evidence required:** Native Android session using an explicitly supported non-Play verification build; Vendor browser session; sanitized BFF/Backend traces and persisted-record assertions; automated focused tests on exact deployed SHAs; invite, tenant/foreign-owner, one-store, city, currency, quote-staleness and duplicate-submit proofs; deletion/privacy evidence. Do not create real customer orders or delete real accounts for verification without separate approval.

### CB-08 — Complete Play policy, listing and reviewer readiness

- **Priority:** P1, **deferred by user decision; not authorized in this phase**
- **Owner:** User/release owner with Mobile support; user manages Play Console, signing and release actions
- **Dependencies:** CB-02, CB-04, CB-07, CB-10, CB-12; CB-01 account type/date decision
- **Scope:** Complete Play app details, Nepal/Kathmandu availability, NPR display, privacy/deletion URL and Data safety, listing/store assets for Bazarify marketplace and vendor-customizable stores, tester/reviewer instructions and support contact. Set a closed track for the invited 20–30 buyers only.
- **Acceptance criteria:** Listing and forms match observed collection/sharing and account deletion; public privacy/deletion URLs work; reviewer access is available without direct APK distribution; only the invited buyer cohort receives closed-track access; release selection cannot target production; app entry and store/catalogue scope match CB-01. Play account type/date and EAS configuration are checked and recorded.
- **Evidence required:** Play Console checklist/export or owner sign-off, accessible URL checks, sanitized form review, tester opt-in confirmation, and track/release-status evidence. Keep reviewer credentials in the approved secret channel.

### CB-09 — Operate the invited beta and decide next gate

- **Priority:** P1
- **Owners:** Product/release owner with Backend, Vendor, Consumer and Mobile on-call contacts
- **Dependencies:** CB-07 and CB-08
- **Scope:** The user invites 2–3 vendors (one store each) and 20–30 buyers, handles support/feedback through the agreed email and WhatsApp contacts, monitors health and decides whether to continue, pause or expand. Track production-access eligibility separately.
- **Acceptance criteria:** Invite count and roles remain bounded; support channels have real contact details and a reachable owner; named operators monitor auth, catalogue, delivery quotes, orders, fulfillment, COD/refunds, crashes and support; rollback contacts are reachable; unresolved P0s block expansion; continuation/hold decisions are recorded. Public registration and production access remain out of scope.
- **Evidence required:** Cohort/opt-in evidence, beta dashboard or operational check log, issue triage and incident notes, rollback readiness, and a documented go/hold decision.

### CB-10 — Enforce invite-only vendor and buyer access

- **Priority:** P0
- **Owners:** Backend, Vendor, Consumer, Mobile
- **Dependencies:** CB-01 and CB-03; invite gates must build on the approved production-safe authentication path
- **Scope:** Enforce production invite gates for both vendor and buyer account creation and beta capabilities. Public registration is deferred. Vendor and buyer invitations must be separate, role-scoped and auditable; the gate must be enforced by Backend/auth authority, not only hidden UI.
- **Acceptance criteria:** Non-invited users cannot create or access beta vendor/buyer accounts through direct API, web or mobile routes; valid invitations allow only the intended role; invalid, expired, revoked, reused and cross-role invitations fail closed; invitation use is replay-safe; invite-only controls remain active in production; release reviewers have a separate least-privileged access path.
- **Evidence required:** Backend auth/invitation tests, Vendor and Consumer route/contract tests, native Mobile entry-flow tests, hostile direct-endpoint checks against the beta deployment, role-scope evidence, and sanitized production configuration review. No invites are sent during implementation verification.

### CB-11 — Import the approved backup catalogue

- **Priority:** P1, **blocked pending separate explicit user authorization**
- **Owners:** Backend, Vendor
- **Dependencies:** CB-05 and CB-06; approval is a separate prerequisite and is not granted by this plan
- **Scope:** If the beta requires live backup products, safely load the approved subset from the 1,193-product backup through the established importer, preserving vendor-created product flows. Do not inspect, restore or resume the unrelated historical `pgdata.tar.gz` task.
- **Acceptance criteria:** After separate approval, the selected source is verified, dry-run results are reviewed, products map to the intended one-store-per-vendor/catalogue ownership, and rerunning the import does not duplicate products or corrupt vendor-created items. Any data loaded into production is limited to the separately approved set and has a reconciliation/rollback record.
- **Evidence required:** Approved import scope, importer dry-run and mapping report, isolated import tests, product/ownership/price/stock reconciliation, idempotent rerun evidence, and explicit pre/post production count review before any real load. Until authorization, only non-mutating code/contract evidence may be collected; no backup data is loaded.

### CB-12 — Deliver vendor-customizable store branding

- **Priority:** P1
- **Owners:** Backend, Vendor, Consumer, Mobile
- **Dependencies:** CB-01, CB-05 and CB-06, plus the existing [configurable branding Slice C plan](TASK-configurable-branding-plan.md#c--store-marks-and-marketplace-branding-transport); reconcile current refs before starting
- **Scope:** Keep Bazarify as the marketplace brand while enabling each beta vendor to configure its own store identity and ensuring the store brand reaches public Consumer and native Mobile storefront surfaces. Reuse the existing branding plan; do not fork a parallel branding design.
- **Acceptance criteria:** An authorized store owner can replace/clear only their own store branding; another tenant/store is denied; public store payloads expose only approved branding fields; Consumer and Mobile render distinct configured store identities while preserving Bazarify marketplace identity; missing, cleared and legacy-null branding render correctly.
- **Evidence required:** Backend tenant/store authorization and asset lifecycle tests; Vendor browser replace/clear flow; Consumer and Mobile schema parity and public-store tests; native rendering evidence; cross-tenant denial and cleanup proof. No claim of readiness until this Slice C is delivered to the candidate release refs.

## Dependency order and critical path

```text
CB-01
 ├─ CB-02 ─────────────────────────────────┐
 ├─ CB-03 ─ CB-10 ─ CB-05 ─ CB-06 ─ CB-12 ─┼─ CB-07 ─┐
 └─ CB-04 (deferred) ────────────────────────────── CB-08 ─ CB-09
                                                   └────────┘
 └─ CB-11* (optional; separate authorization)
```

`CB-11*` proceeds only after separate import authorization and is an additional CB-07 dependency only if backup items are required in the live cohort. The product-readiness path is **CB-01 → CB-03 → CB-10 → CB-05 → CB-06 → CB-12 → CB-07 → CB-09**. The deferred Play path adds CB-04 and CB-08 before any Play closed-test release. CB-02 is an independent privacy blocker before cohort operation and also gates CB-08. Do not start CB-07 against unknown deployment refs or unapproved live data.

## Release gates

1. **Decision gate:** CB-01’s seven choices, retention schedule, ownership and support plan are recorded. CB-01 completion does not pass any technical/operational evidence gate.
2. **Security/privacy gate:** CB-02, CB-03 and CB-10 accepted; deletion/anonymization policy is real and invite-only access for both vendors and buyers is enforced in production.
3. **Operational gate:** CB-05/06 accepted; deployed release SHAs are reconciled; exactly one store per invited vendor is ready; inventory and vendor-created catalogue flows are healthy; coverage is Kathmandu-only, quotes use NPR/`Asia/Kathmandu`, COD is vendor-operated, and commission is zero.
4. **Brand/product gate:** CB-12 is delivered and CB-07 passes on native Android and Vendor browser against intended production releases, including isolation, invite-only entry, catalogue, order and deletion/privacy behavior. Backup data is not represented as live unless separately imported under CB-11 authorization.
5. **Deferred closed-test gate:** CB-04 and CB-08 remain blocked/deferred until separately authorized; then verify AAB, policy/track setup and the invited buyer cohort. The first Play upload is its own explicitly authorized release action; no direct APK distribution.
6. **Cohort gate:** CB-09 records an invite/continue/hold decision, with email/WhatsApp support contacts and an accountable operator. Public registration and eventual production access remain separate.

## Closed testing versus production access

The user reports that the existing personal Play account was created after November 13, 2023 and identity verification is complete, but it has no Bazarify app entry. This report is not independently verified. CB-04/CB-08 and all Play-specific release work are deferred for now. When resumed, verify the Play Console account state and current requirements before submission.

Closed testing is an invited Play testing track and does not itself authorize public launch. For personal developer accounts created after November 13, 2023, Google requires at least 12 testers opted in continuously for 14 days before the developer may apply for production access. That requirement is conditional on the account type/date; confirm it in Play Console. Completing it is an eligibility step, not automatic production approval. See [Google Play testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-CA-3).

Current official requirements consulted: [account deletion and user data](https://support.google.com/googleplay/android-developer/answer/10144311?rd=1), [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en-en), [target API](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe), [Expo Android submission](https://docs.expo.dev/submit/android/), and [EAS submission profile options](https://docs.expo.dev/eas/json/).

## Deferred scope

- Online card/wallet/bank-transfer payments, settlement automation and payment-provider selection.
- Onboarding notifications; the current roadmap treats them as future backlog.
- Actual backup-catalogue data import until CB-11 receives separate explicit authorization. Product support and importer safety are in scope; import execution is not currently authorized.
- iOS App Store/TestFlight launch, open testing and public production rollout.
- Platform commissions, coupons/promotions, loyalty/rewards, advanced analytics, multi-store participation, automated returns/refunds, online payments and in-app support chat.
- Broad performance/load work beyond agreed cohort capacity and observed beta risks.

## Affected modules and documentation impact

Future app work is owned by the siblings listed per story; Consumer remains a proxy and is not a buyer UI. This planning task changes only:

- `REPORTS/TASK-closed-beta-readiness-analysis.md` — evidence and known gaps.
- `REPORTS/TASK-closed-beta-readiness-plan.md` — story map and gates.
- `MEMORY/ACTIVE_CONTEXT.md` — discoverable top-level resume checkpoint; existing branding context is retained below it.

No invariant or architecture ownership changes are proposed by this plan.

## Verification strategy

- For each story, verify against the exact candidate refs, focused unit/contract/integration tests, and real native/browser behavior appropriate to its boundary.
- For hosted stories, capture deployment SHA and sanitized environment evidence; do not substitute local test evidence for deployment proof.
- For Mobile/Play, after CB-04/CB-08 are separately resumed, inspect the actual AAB package, version and target API; confirm selected submission track, app-signing identity, privacy links, Data safety and tester access.
- At every story Verification Gate, record changed paths, test outputs, runtime evidence, remaining risks and rollback. Do not combine story acceptance with an unapproved deployment or upload.
- Final documentation check: all story IDs and dependencies resolve, every acceptance criterion maps to evidence, all Brain links resolve, and historical report bodies remain unchanged.

## Chunking decision

Deliver one story per independently reviewable slice. CB-02 spans Backend, Vendor, Consumer and Mobile: Backend owns the lifecycle, Vendor handles owner/staff tenancy workflows, and Consumer/Mobile provide the buyer-facing paths. CB-03 spans Backend/Vendor auth safety; CB-10 separately covers invite enforcement across Backend and all three clients. CB-12 spans Backend, Vendor, Consumer and Mobile to deliver vendor-customizable store branding. CB-07 is the intentionally integrated four-app journey verification story; it depends on these discrete fixes and operational setup rather than mixing their implementation. CB-11 stays an optional, separately authorized data operation.

## Recommended first story

CB-01 is complete as a planning/operating-decision record, not a technical readiness gate. CB-02 policy and the CB-02A inventory/lifecycle contract are documented locally; next, close CB-02A's field-level legal/accounting review and obtain provider/restore evidence, then implement CB-02B (Backend lifecycle/blockers) and CB-02C (OTP/SMS contracts) in dependency order. CB-02D cross-store erasure/restore depends on B/C and CB-05 evidence; CB-02E client and restricted dashboard surfaces depend on the Backend contracts; CB-02F integrates synthetic tests and owner sign-off. CB-03 log/auth safety, CB-05 provider evidence and CB-09 contact provisioning are release gates; CB-10 invite enforcement remains necessary for same-phone re-registration. CB-04/08 stay deferred pending a later user decision. Do not start CB-11 data import without separate user authorization.

## Resumable checkpoint

The seven CB-01 operating decisions and retention schedule are recorded; CB-01 remains a planning record, not technical evidence. Its commit is `ec96f2aca0124c04172cce81c31822ad3adb2654`. The initial four-file CB-02 policy baseline was committed/pushed to Brain `origin/main` at `736ce28207b65f7b86d087455c03693d38b3aa14`. The user has now approved seven additional CB-02A operating decisions covering phone recovery, non-blocking informational SMS, retained fields/account-link severing, immutable six-year admin audit, transfer/OTP/one-store rules, hourly alerts/dashboard, and isolated 30-day-backup restore with separate replay register. Updated CB-02 analysis/plan, CB-02A contract, master plan and Active Context are local and uncommitted. No implementation, provider action, production/backup access, import or Play work occurred. CB-04/08 remain deferred; CB-11 import remains separately unauthorized. Re-resolve/reconcile sibling source and deployed refs before implementation; hosted SHAs remain unknown.
