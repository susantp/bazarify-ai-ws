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

## Assumptions and decisions required

Before app stories begin, the product/release owner should decide:

1. First beta countries/cities and the service-area boundary.
2. Which environment receives the beta: a dedicated beta/staging deployment or production behind invite controls.
3. Which tenants, stores, catalogue, quantities, and vendor operators are in scope; whether the 1,193-product backup is needed at all.
4. COD collection, cancellation, return/refund, reconciliation, and customer-support ownership.
5. Data-retention/deletion policy and public privacy-policy owner/contact.
6. Google Play account type and creation date, app ownership, service-account/signing-key owner, and the tester cohort.
7. Whether the current default marketplace branding is acceptable; configurable store/marketplace branding Slice C is not a beta prerequisite unless the product owner says it is.

## Story map

Stories are independently deliverable, have stable IDs, and should each use the owning repository’s normal branch and Verification Gate. A later implementation task must re-resolve repository roots and reconcile branches before work. `Evidence required` means the Verification Gate artifact expected for that story.

### CB-01 — Freeze beta scope and operating contract

- **Priority:** P0 prerequisite
- **Owner:** Product/release owner; Brain records the accepted decisions
- **Dependencies:** None
- **Scope:** Define invite cohort, geography, environment, COD-only terms, catalogue target, support and escalation, refund/cancellation procedure, privacy owner, and Play account path. Identify excluded capabilities.
- **Acceptance criteria:** A reviewed beta brief names the environment and release refs, seller/buyer cohort, supported delivery area, catalogue source, COD operations, support contact, data-retention owner, Play account type/date, and explicit out-of-scope features. Unanswered decisions are marked blockers, not assumptions.
- **Evidence required:** Approved decision record and traceable links to this plan and the relevant product/operations procedures.

### CB-02 — Implement account deletion and truthful privacy surfaces

- **Priority:** P0
- **Owners:** Mobile, Consumer, Backend
- **Dependencies:** CB-01 for retention and legal/product decisions
- **Scope:** Provide a discoverable in-app deletion request, an external web request resource, a real Backend-owned deletion/request lifecycle, accurate response states, and accessible privacy/terms surfaces. Define deletion versus records retained for legal/security obligations; avoid claiming immediate deletion if the process is asynchronous.
- **Acceptance criteria:** A signed-in buyer can find and submit an in-app request; a user without the app can submit an external request; requests are authenticated or otherwise safely identity-verified; the backend records and processes requests idempotently; retained records and exceptions follow the approved retention policy; the app and web surfaces show accurate status and contact guidance; tenant/order/account access is revoked according to policy.
- **Evidence required:** Backend tests for authorization, request idempotency, lifecycle and retained data; Consumer schema/route tests; Mobile native navigation and request-state verification; privacy-link availability and reviewed policy text; cross-account denial proof. No real account deletion during tests.

### CB-03 — Make verification auth safe for hosted environments

- **Priority:** P0
- **Owners:** Backend, Vendor
- **Dependencies:** CB-01 environment decision
- **Scope:** Remove or isolate fixed verification personas from beta/production access, make backend bypass and Vendor bootstrap guards fail closed under production configuration, configure real OTP/auth dependencies, and retain usable controlled reviewer access without public test credentials.
- **Acceptance criteria:** Automated tests prove the Vendor bootstrap and Backend bypass cannot be used when production settings are active, including conflicting public/server environment values; production login uses the approved provider and rate limits; test identities are not usable as public credentials; reviewer access has a documented, reusable and least-privileged method.
- **Evidence required:** Route and auth tests for dev versus production configuration; sanitized deployment environment review; HTTP denial evidence from the deployed beta environment; approved reviewer-account instructions stored in the authorized Play process, not in source or public docs.

### CB-04 — Add a safe Android closed-test build/submission path

- **Priority:** P0
- **Owner:** Mobile
- **Dependencies:** CB-01; can proceed in parallel with CB-02/CB-03
- **Scope:** Add an explicit closed-testing EAS submit profile or documented manual Play path. Separate internal/closed submission from production. Resolve the APK staging profile if it is intended for Play. Verify package, version source, API origin, target API, signing and maps-key restrictions.
- **Acceptance criteria:** A release-candidate Android AAB is built from the agreed release ref; its package is the intended Play app, version code is unique/monotonic, target API is 36+, production API origin is correct, signing identity is understood, and the selected profile cannot submit to production accidentally. Google Maps key restrictions include the Play app-signing certificate where required.
- **Evidence required:** Sanitized EAS build metadata, AAB manifest/API inspection, package/version/signing fingerprint reconciliation, profile review, and a dry-run or non-releasing track selection check. No production submission.

### CB-05 — Verify hosted deployment configuration and readiness

- **Priority:** P1
- **Owners:** Backend, Vendor, Consumer
- **Dependencies:** CB-01 and CB-03
- **Scope:** Verify the intended Laravel Cloud and Vercel revisions/configuration, origins, auth/session cookies, OTP provider, storage, queues/workers, onboarding bootstrap, diagnostics, and rollback procedure for the selected beta environment.
- **Acceptance criteria:** Each hosted service reports the intended release ref and healthy dependencies; the Backend onboarding bootstrap completes before traffic; import/object storage and async workers are configured where needed; Vendor/Consumer target the intended Backend; sensitive debug routes are unavailable; no secret is exposed in logs or browser responses; rollback instructions identify the last known-good deployment.
- **Evidence required:** Provider deployment IDs/SHAs, sanitized environment checklist, health and representative non-mutating API evidence, worker/storage readiness evidence, and rollback rehearsal or documented reversible path. Use only explicitly authorized provider access.

### CB-06 — Prepare vendors, catalogue, inventory and delivery operations

- **Priority:** P1
- **Owners:** Backend, Vendor
- **Dependencies:** CB-01, CB-05
- **Scope:** Onboard only approved tenants/stores, ensure category/readiness state, choose and validate the catalogue, establish stock and service areas, set delivery policies, and document manual fulfillment/COD/refund handling. Import only the selected catalogue if required.
- **Acceptance criteria:** Every invited store is active, authorized, category-ready, discoverable and assigned a supported service area; each beta product has valid ownership, price, stock and sellability; delivery policy/quote produces the agreed fee/promise; unavailable destinations are rejected; COD procedures reconcile order amounts and returns. If importing backup products, the import is restart-safe, uses approved storage/worker setup and reconciles selected rows without duplicating products.
- **Evidence required:** Vendor browser walkthrough, backend tenant/store/product/inventory assertions, catalogue reconciliation report, delivery-quote fixtures, and operator sign-off. No unapproved broad import or production data mutation.

### CB-07 — Verify the end-to-end invited buyer/vendor journey

- **Priority:** P1
- **Owners:** Backend, Vendor, Consumer, Mobile
- **Dependencies:** CB-02, CB-03, CB-05, CB-06; CB-04 build available for native testing
- **Scope:** On the agreed beta environment, test vendor login/onboarding/product readiness/order fulfillment and buyer registration/login/discovery/address/cart/quote/COD checkout/order history/tracking.
- **Acceptance criteria:** A buyer sees only sellable stores/products, receives a server-derived current quote, cannot place against stale/unavailable stock/quote, and sees one persisted order with matching line, allocation, fees and delivery snapshot; retries do not duplicate orders; buyer tracking is owner-scoped; vendor actions cannot cross tenant/store boundaries; COD collection/refund state is accurate; failures are visible with stable diagnostics and recoverable UI.
- **Evidence required:** Native Android release-candidate session plus corresponding sanitized BFF/backend traces and persisted-record assertions; Vendor browser session; automated focused regression suites on the exact candidate refs; tenant/foreign-owner denial evidence; test-data cleanup/reconciliation record.

### CB-08 — Complete Play policy, listing and reviewer readiness

- **Priority:** P1
- **Owner:** Mobile/release owner
- **Dependencies:** CB-02, CB-04, CB-07; CB-01 account decision
- **Scope:** Complete Play app details, privacy policy URL, Data safety and account-deletion declarations, screenshots/store assets, content rating, target audience, tester instructions, reviewer access and support contact. Confirm closed track and countries.
- **Acceptance criteria:** The listing and forms match observed app behavior and third-party SDK data handling; public privacy/deletion URLs work; app access instructions allow reviewers to exercise gated functions without expiring OTP; closed test has the selected users and country coverage; the release is explicitly on a closed testing track and not production.
- **Evidence required:** Play Console checklist/export or owner sign-off, accessible URL checks, sanitized form review, tester opt-in confirmation, and track/release-status evidence. Keep reviewer credentials in the approved secret channel.

### CB-09 — Operate the invited beta and decide next gate

- **Priority:** P1
- **Owners:** Product/release owner with Backend, Vendor, Consumer and Mobile on-call contacts
- **Dependencies:** CB-07 and CB-08
- **Scope:** Invite the agreed cohort, monitor service and order health, collect actionable feedback, triage defects, and decide whether to continue, pause or expand. Track the separate production-access eligibility path.
- **Acceptance criteria:** Named owners monitor auth, catalogue, quote, order, fulfillment, COD/refund, crashes and support; incident and rollback contacts are reachable; invite count is bounded; unresolved P0s block continued expansion; each expansion decision is recorded. Public production rollout is not implied.
- **Evidence required:** Cohort/opt-in evidence, beta dashboard or operational check log, issue triage and incident notes, rollback readiness, and a documented go/hold decision.

## Dependency order and critical path

```text
CB-01
 ├─ CB-02 ───────────────┐
 ├─ CB-03 ── CB-05 ─ CB-06 ─┐
 └─ CB-04 ──────────────────┼─ CB-07 ─ CB-08 ─ CB-09
                            └──────────┘
```

Critical path: **CB-01 → CB-03/CB-05 → CB-06 → CB-07 → CB-08 → CB-09**. CB-02 is a policy blocker before Play closed testing and also gates CB-08. CB-04 can progress in parallel after scope is set. Do not start CB-07 against unknown deployment configuration or unapproved catalogues.

## Release gates

1. **Scope gate:** CB-01 decisions accepted; environment, cohort, geography and COD operating model are explicit.
2. **Security/privacy gate:** CB-02 and CB-03 accepted; production-facing test access is closed and deletion/privacy surfaces are real.
3. **Operational gate:** CB-05 and CB-06 accepted; deployed refs, bootstrap, workers, catalogue, stock, delivery and seller process are ready.
4. **Product gate:** CB-07 passes on the native Android candidate and Vendor browser against the intended deployed environment, including ownership/isolation and order reconciliation.
5. **Closed-test gate:** CB-04 and CB-08 accepted; AAB and Play policy/track/tester setup are ready. The first upload must be explicitly authorized as its own release action.
6. **Cohort gate:** CB-09 records an invite/continue/hold decision. Production access remains separate.

## Closed testing versus production access

Closed testing is an invited Play testing track and does not itself authorize public launch. For personal developer accounts created after November 13, 2023, Google requires at least 12 testers opted in continuously for 14 days before the developer may apply for production access. That requirement is conditional on the account type/date; confirm it in Play Console. Completing it is an eligibility step, not automatic production approval. See [Google Play testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-CA-3).

Current official requirements consulted: [account deletion and user data](https://support.google.com/googleplay/android-developer/answer/10144311?rd=1), [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en-en), [target API](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe), [Expo Android submission](https://docs.expo.dev/submit/android/), and [EAS submission profile options](https://docs.expo.dev/eas/json/).

## Deferred scope

- Online card/wallet/bank-transfer payments, settlement automation and payment-provider selection.
- Configurable branding Slice C unless default marketplace/store branding is explicitly unacceptable for this cohort.
- Onboarding notifications; the current roadmap treats them as future backlog.
- Importing all 1,193 backup products unless CB-01 chooses that catalogue. Catalogue selection and safe import readiness are in CB-06.
- iOS App Store/TestFlight launch, open testing and public production rollout.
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

Deliver one story per independently reviewable slice. CB-02 crosses three repos because account deletion must be owned by Backend and consumed by both clients. CB-03 spans Backend/Vendor auth safety. CB-07 is the only intentionally integrated four-app verification story; it depends on the discrete fixes and operational setup rather than mixing their implementation.

## Recommended first story

Start with **CB-01 — Freeze beta scope and operating contract**. It resolves environment, geography, catalogue, COD operations, privacy ownership, tester/account prerequisites, and support responsibilities that materially change the acceptance criteria of all other stories. After its decision record, CB-02, CB-03 and CB-04 can start in parallel; CB-05 follows CB-03.

## Resumable checkpoint

The current task is documentation-only planning. No story implementation, tests, deployment checks, Play Console changes, branch changes, commits, or pushes have been performed. To resume, open Brain and read this plan plus `TASK-closed-beta-readiness-analysis.md`; begin by resolving CB-01 decisions, then take CB-02/03/04 as separate approved slices. Re-resolve every sibling before any future search or edit and retain the listed release SHAs as the planning baseline until reconciled.
