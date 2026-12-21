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

The following seven decisions were approved by the user on 2026-12-17. They set product scope; they do **not** prove that current code or deployments implement/enforce it.

1. **Location and money:** Nepal, retaining the `ne` dynamic selector; Kathmandu only; NPR; `Asia/Kathmandu`. Vendor-defined delivery coverage is limited to Kathmandu. Verify `ne` versus the `NP` value used by delivery rules, actual city enforcement, and the admin permissions needed for vendors to manage coverage.
2. **Environment and release baseline:** production with invite controls for both vendors and buyers. Backend/Laravel Cloud, Vendor and Consumer BFF/Vercel, and Mobile/Android Play closed testing. `release-next` is the intended source branch for all four repositories; actual deployed SHAs are unknown.
3. **Participants and products:** 2–3 invited vendors, exactly one beta store per vendor, and 20–30 invited buyers. Support the existing 1,193-product backup catalogue and vendor-created products. Vendors manage their product pricing and stock. This decision does not authorize importing the backup catalogue or resuming any `pgdata.tar.gz` work.
4. **Fulfillment and money collection:** vendors handle delivery, COD collection and refunds. Cancellation is permitted until dispatch. Returns are limited to damaged, incorrect or defective items. No platform commission during beta.
5. **Support and privacy:** the user handles support/feedback by email and WhatsApp. Bazarify owns privacy and account deletion. Deletion anonymizes personal data while retaining necessary transaction records. Support contact details, retention periods, and any unassigned owner for retention obligations remain open.
6. **Android testing:** the user manages Play Console, signing and releases. Google Play closed testing is for the invited 20–30 buyers; no direct APK distribution. Play account type/date and actual EAS configuration remain unverified.
7. **Features and brand:** preserve Bazarify marketplace branding and include vendor-customizable store branding. Include vendor onboarding, tenant isolation, catalogue/inventory, discovery/search, cart/checkout, configurable delivery, COD, order tracking/fulfillment, deletion/privacy, and invite-only access. Defer online payments, iOS distribution, public registration, platform commissions, coupons/promotions, loyalty/rewards, advanced analytics, multi-store participation, automated returns/refunds, and in-app support chat.

## Remaining decisions and evidence blockers

- Set the support email address and WhatsApp contact; name an accountable retention owner and retention periods for data that must remain after anonymization.
- Verify how the `ne` dynamic selector maps to delivery rules (`NP` in examples), and prove active store rules reject destinations outside Kathmandu.
- Verify whether the invited vendor role is a tenant admin or another role; current Backend policy writes require `TenantRole::ADMIN`.
- Verify invite gating on both vendor and buyer registration in production. Do not treat the approved requirement as an existing capability.
- Confirm Play account type/creation date and inspect current EAS profiles, credentials and deployed SHAs.
- The backup catalogue is in scope, but its import is not authorized. A separate explicit approval is required before loading data; until then, do not represent the backup products as present in beta.
- Store branding Slice C remains planned in the existing configurable-branding plan; it must be delivered and verified before claiming vendor-customizable store branding is available.

## Story map

Stories are independently deliverable, have stable IDs, and should each use the owning repository’s normal branch and Verification Gate. A later implementation task must re-resolve repository roots and reconcile branches before work. `Evidence required` means the Verification Gate artifact expected for that story.

### CB-01 — Freeze beta scope and operating contract

- **Priority:** P0 prerequisite
- **Owner:** Product/release owner; Brain records the accepted decisions
- **Dependencies:** None
- **Scope:** Define invite cohort, geography, environment, COD-only terms, catalogue target, support and escalation, refund/cancellation procedure, privacy owner, and Play account path. Identify excluded capabilities.
- **Acceptance criteria:** The seven agreed decisions above are recorded without changing their scope. The brief specifies production with invite-only vendor and buyer access; the 2–3 vendor / one-store-each and 20–30 buyer cohort; Kathmandu/NPR/`Asia/Kathmandu`; vendor-run Kathmandu delivery and COD; support channels; privacy/deletion intent; Play closed testing with no direct APK; both catalogue sources; and every deferred feature. It explicitly lists unresolved contact/retention ownership and period, `ne`/`NP` mapping, city enforcement, vendor authority, Play account/EAS state and deployed SHAs. CB-01 remains open until those blockers have owners and required evidence or an explicit accepted deferral.
- **Evidence required:** User-approved decision record, named owners and resolution path for each blocker, and traceable links to this plan and relevant operational procedures.

### CB-02 — Implement account deletion and truthful privacy surfaces

- **Priority:** P0
- **Owners:** Mobile, Consumer, Backend
- **Dependencies:** CB-01 for retention and legal/product decisions
- **Scope:** Provide a discoverable in-app deletion request, an external web request resource, a real Backend-owned deletion/request lifecycle, accurate response states, and accessible privacy/terms surfaces. Anonymize personal data on deletion while retaining necessary transaction records under a documented schedule and accountable owner; do not claim immediate deletion if processing is asynchronous.
- **Acceptance criteria:** A signed-in buyer can find and submit an in-app request; a user without the app can submit an external request; identity is safely verified; backend processing is idempotent; personal data is anonymized and only approved necessary transaction records remain; access is revoked according to policy; the app/web accurately explain status, retention and support channels. This story cannot close until contact details, retention periods and accountable retention ownership are resolved.
- **Evidence required:** Backend tests for authorization, request idempotency, anonymization and retained records; Consumer route/schema tests; Mobile native navigation and request-state verification; accessible policy/deletion links and reviewed policy text; cross-account denial proof. No real account deletion during tests.

### CB-03 — Make verification auth safe for hosted environments

- **Priority:** P0
- **Owners:** Backend, Vendor
- **Dependencies:** CB-01 environment decision
- **Scope:** Remove or isolate fixed verification personas from production access, make backend bypass and Vendor bootstrap guards fail closed, configure real OTP/auth dependencies, and retain controlled reviewer access without public test credentials. Pair with CB-10 for invite-only registration.
- **Acceptance criteria:** Tests prove the Vendor bootstrap and Backend bypass cannot be used under production settings, including conflicting public/server environment values; production login uses the approved provider and rate limits; no fixed verification identity is publicly usable; reviewer access is documented, reusable and least-privileged. Invite-only creation is accepted under CB-10, not inferred from these route guards.
- **Evidence required:** Route and auth tests for dev versus production configuration; sanitized deployment environment review; HTTP denial evidence from the deployed beta environment; approved reviewer-account instructions stored in the authorized Play process, not in source or public docs.

### CB-04 — Add a safe Android closed-test build/submission path

- **Priority:** P0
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
- **Dependencies:** CB-02, CB-03, CB-04, CB-05, CB-06, CB-10, CB-12; CB-11 data-path evidence if backup products are included in the live cohort
- **Scope:** Verify vendor onboarding, tenant isolation, one-store-per-vendor scope, catalogue/inventory, search/discovery, address, cart/checkout, Kathmandu-only delivery, NPR/COD, order tracking/fulfillment and deletion/privacy on the intended production releases. Exercise invite-only vendor and buyer entry. Verify both vendor-created and backup catalogue code paths without loading backup data unless CB-11 is separately approved.
- **Acceptance criteria:** Only invited vendors/buyers can register/access beta capabilities; each beta vendor has one authorized store; buyers see sellable products and a current server quote only for Kathmandu; non-Kathmandu addresses are unavailable; NPR totals reconcile with inventory, allocation and saved delivery snapshot; commission is zero; stale quotes/stock and retry attempts cannot create duplicate orders; vendor actions remain tenant/store scoped; vendor fulfillment, COD, cancellation-until-dispatch and eligible returns follow policy; deletion requests anonymize personal data while retaining only approved transaction records; failures are visible and recoverable.
- **Evidence required:** Native Android release-candidate session; Vendor browser session; sanitized BFF/Backend traces and persisted-record assertions; automated focused tests on exact deployed SHAs; invite, tenant/foreign-owner, one-store, city, currency, quote-staleness and duplicate-submit proofs; deletion/privacy evidence. Do not create real customer orders or delete real accounts for verification without separate approval.

### CB-08 — Complete Play policy, listing and reviewer readiness

- **Priority:** P1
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
 ├─ CB-03 ─ CB-10 ─ CB-05 ─ CB-06 ─ CB-12 ─┼─ CB-07 ─ CB-08 ─ CB-09
 ├─ CB-04 ──────────────────────────────────┘
 └─ CB-11* (optional; separate authorization)
```

`CB-11*` proceeds only after separate import authorization and is an additional CB-07 dependency only if backup items are required in the live cohort. Critical path: **CB-01 → CB-03 → CB-10 → CB-05 → CB-06 → CB-12 → CB-07 → CB-08 → CB-09**. CB-02 is an independent privacy blocker before Play testing and also gates CB-08. CB-04 can progress in parallel after CB-01. Do not start CB-07 against unknown deployment refs or unapproved live data.

## Release gates

1. **Scope gate:** CB-01’s seven choices are captured, then its open contact/retention, country-code, city-enforcement, permission, Play-account and deployment-evidence blockers have named owners and accepted resolution paths.
2. **Security/privacy gate:** CB-02, CB-03 and CB-10 accepted; deletion/anonymization policy is real and invite-only access for both vendors and buyers is enforced in production.
3. **Operational gate:** CB-05/06 accepted; deployed release SHAs are reconciled; exactly one store per invited vendor is ready; inventory and vendor-created catalogue flows are healthy; coverage is Kathmandu-only, quotes use NPR/`Asia/Kathmandu`, COD is vendor-operated, and commission is zero.
4. **Brand/product gate:** CB-12 is delivered and CB-07 passes on native Android and Vendor browser against intended production releases, including isolation, invite-only entry, catalogue, order and deletion/privacy behavior. Backup data is not represented as live unless separately imported under CB-11 authorization.
5. **Closed-test gate:** CB-04 and CB-08 accepted; AAB, policy/track setup and the 20–30 invited buyer cohort are ready. The first Play upload is its own explicitly authorized release action; no direct APK distribution.
6. **Cohort gate:** CB-09 records an invite/continue/hold decision, with email/WhatsApp support contacts and an accountable operator. Public registration and eventual production access remain separate.

## Closed testing versus production access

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
- For Mobile/Play, inspect the actual AAB package, version and target API; confirm selected submission track, app-signing identity, privacy links, Data safety and tester access.
- At every story Verification Gate, record changed paths, test outputs, runtime evidence, remaining risks and rollback. Do not combine story acceptance with an unapproved deployment or upload.
- Final documentation check: all story IDs and dependencies resolve, every acceptance criterion maps to evidence, all Brain links resolve, and historical report bodies remain unchanged.

## Chunking decision

Deliver one story per independently reviewable slice. CB-02 crosses three repos because account deletion must be owned by Backend and consumed by both clients. CB-03 spans Backend/Vendor auth safety; CB-10 separately covers invite enforcement across Backend and all three clients. CB-12 spans Backend, Vendor, Consumer and Mobile to deliver vendor-customizable store branding. CB-07 is the intentionally integrated four-app journey verification story; it depends on these discrete fixes and operational setup rather than mixing their implementation. CB-11 stays an optional, separately authorized data operation.

## Recommended first story

CB-01 remains the first story and is **not complete**: the seven scope choices are accepted, but support contacts, retention periods/accountability and technical proof items remain open. Close those decisions and assign evidence owners first. Then CB-02, CB-03, CB-04 and CB-10 can proceed as separate slices; CB-05 follows CB-03 and CB-10. Do not start CB-11 data import without separate user authorization.

## Resumable checkpoint

The current task is documentation-only planning. The user approved the seven CB-01 scope choices; CB-01 remains open for the blockers listed above. No app implementation, data import, `pgdata.tar.gz` work, tests, deployment checks, Play Console changes, branch changes, commits or pushes occurred in this update. To resume, read this plan and `TASK-closed-beta-readiness-analysis.md`; finish CB-01 owners/open items, then separately plan/authorize CB-02, CB-03, CB-04 and CB-10. Keep CB-11 blocked until separate explicit import authorization. Re-resolve each sibling and reconcile current `release-next` refs before future work; actual production SHAs remain unknown.
