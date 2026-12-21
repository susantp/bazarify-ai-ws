# CB-02 account deletion and privacy — plan draft

**Status:** Local documentation plan. The requirements below are user-approved; proposed state model and technical controls require implementation review. No implementation or sibling edits are authorized by this plan. It is not a compliance sign-off.

## Problem statement

Implement the CB-01 approved privacy and account-deletion operating policy across the native buyer app, public web request surface, Backend lifecycle and relevant vendor-facing policy surface. Allow a user to request deletion without hiding retained transaction records or misrepresenting completion. Keep sensitive data secure and minimize it across primary stores, logs, support systems and backups.

Read the paired [CB-02 analysis](TASK-closed-beta-cb-02-account-deletion-privacy-analysis.md) and the parent [closed beta plan](TASK-closed-beta-readiness-plan.md).

## Confirmed facts

- CB-01 decisions and retention periods are approved; contact provisioning and legal/accounting review remain before-launch gates.
- Current local source has no Backend account-deletion lifecycle. Consumer's web form is not connected to Backend; Mobile has a no-screen setting entry and placeholder privacy copy.
- Backend account data links to saved addresses, Sanctum tokens, orders, vendor store/onboarding and tenant memberships; order address snapshots are separate from saved addresses. User-keyed Redis cart and search history have independent TTLs.
- Sensitive auth data is logged in source code. Production logs and actual deployed state have not been inspected.
- All inspected siblings were clean at their `release-next` local HEADs listed in the paired analysis. Those SHAs are planning evidence only.

## User-approved requirements

The following six sections are binding product requirements for CB-02. They are not implementation or deployment evidence.

1. **All account types:** buyer self-service deletion; vendor-owner deletion after business closure or ownership transfer; staff membership cleanup; controlled platform-administrator process.
2. **Intake, confirmation and grace:** in-app authenticated and external web paths; fresh OTP to the registered phone even when already logged in; explicit confirmation; throttling; SMS on confirmation, cancellation and completion. On final confirmation suspend access and revoke all sessions/tokens. A reversible seven-day grace is cancellable only with a fresh OTP. Irreversible processing begins after grace. Anonymize account personal data no later than 30 days after final confirmation.
3. **Blockers before confirmation:** active orders must complete or be cancelled; refunds/disputes must be resolved; owners must close or transfer their business; replace the last tenant administrator or close the tenant. Bazarify support exceptions are controlled and audited. Grace begins only after all blockers resolve and the user completes final confirmation.
4. **Data outcomes:** anonymize name; remove phone after the approved informational-SMS retries and no later than day 30 even if delivery fails; remove email, photos/storage copies, saved addresses/GPS, credentials, carts, searches, device tokens and memberships. Anonymize order recipient details unless required. Preserve necessary vendor business/financial records, order items/quantities, taxes, amounts, invoices, refunds, delivery fees and payment status under CB-01's six-year policy and exceptions. Use generic labels such as “Deleted customer.” Release the phone for a new account only after deletion completes; beta invite is still required. Never reconnect the new account to prior history.
5. **Grace and ordinary retention:** retain the current seven-day cart expiry within the 30-day maximum. Search history is retained 30 days and can be cleared manually. Saved items stay until removed or account deletion. Remove device tokens on device logout/invalidation. Data is inaccessible during grace while normal expiry continues; cancellation restores only unexpired items. Purge remaining personal data after grace.
6. **Holds, audit and operations:** user/platform owner personally approves narrow justified legal holds and sets review dates. Keep minimal non-identifying deletion-audit evidence six years; audit every admin exception. Retry automatically and alert failures; authorized admins can retry/resume; alert the owner before the 30-day deadline. No PII in logs. Permanent deletion survives backup restoration and is reapplied after a restore. Owner compliance review is quarterly as a policy requirement; no reminder or review has been scheduled. Obtain legal review before launch.

The seven additional decisions below refine this base set. In particular, informational SMS is attempted on the approved retry schedule but can never block OTP-confirmed deletion/cancellation or extend day 30; the phone is removed by the deadline even if delivery failed.

## Additional user-approved CB-02A decisions (2026-12-17)

The detailed [CB-02A inventory/lifecycle contract](TASK-closed-beta-cb-02a-data-inventory-lifecycle-contract.md) is the local authority for these seven approved operational decisions and their evidence mapping:

1. Platform-owner-approved manual beta phone recovery with account-ownership checks, replacement-phone OTP verification and audit; never automate or bypass deletion OTP.
2. Fresh OTP remains mandatory during provider outages. After OTP-confirmed deletion/cancellation, informational SMS failure is non-blocking and never extends the 30-day deadline. Retry at 5 minutes, 30 minutes, 2 hours and 24 hours; alert on exhaustion and stop before phone removal.
3. Retain necessary order/invoice IDs, product name/SKU/quantity, financial amounts/prices/discounts/taxes/fees, payment/COD status, refund, fulfillment/time and required vendor IDs for the six-year schedule. Remove direct buyer/recipient contact and destination data, sever account links, show “Deleted customer,” and never reattach history. Legal identifiers are restricted exceptions after review.
4. Six-year append-only, restricted admin audit with immutable internal actor IDs, non-identifying request refs, action/time/state, structured reason/approval references, no direct personal details/OTP/secrets, and correction-by-new-entry. Audit recovery, overrides, holds, transfers, retry/resume, grace reactivation and restore replay; preserve accountability after staff departure.
5. Platform owner approves beta vendor transfers; both parties complete fresh OTP. One store per vendor; replace last tenant admin or close tenant; preserve required business records and all prior blockers.
6. Hourly checks; day 14 warning, day 21 high, day 27 critical, day 30 breach incident review. Auto-retry jobs, then immediately alert owner on exhaustion. Admin email for exhaustion; email plus WhatsApp for critical; no PII. Restricted monitoring/retry/resume dashboard is initial scope.
7. Thirty-day rolling backups; isolate restores until deletions replay and verify. Separate protected deletion register with minimum replay refs and no raw phone/email from the six-year audit. Verify provider retention before beta; quarterly restore/replay tests are policy only, not scheduled.

## Remaining evidence and policy gaps

- Legal/accounting review must approve the six-year field-level matrix and any restricted identifier exception; preserve only the minimum transaction proof.
- Actual SMS provider, delivery semantics, notification queue, host/storage/log/backup providers, retention behavior and deployed SHAs are unknown. Confirm all before beta; source defaults are not hosted evidence.
- Define acceptable store-transfer/closure evidence and the controlled last-admin replacement/tenant closure process; the platform-owner, two-party OTP and one-store-per-vendor decisions are approved.
- Assign restricted dashboard and deletion-register operators. Verify administrative email and critical WhatsApp destinations via CB-09; no contact/provider was provisioned in this task.
- Confirm hosted personal media, store/product asset and support-record stores; distinguish business continuity from personal-data deletion.
- Review tombstone/link severing, operational deletion-register references and immutable actor-ID linkability/access with legal/security reviewers; six-year admin-audit retention is approved policy but still needs operational proof.

## Root cause analysis

There is no authoritative Backend deletion/request lifecycle. The current web response claims success after format-only phone validation, and the native entry has no request screen. Existing data is split across independent durable and ephemeral stores, and a user soft delete does not perform the approved data lifecycle. Without one server-owned workflow, clients cannot reliably report status or prove that requests, exceptions and downstream copies were handled.

## Affected modules

- Backend AuthManagement: authenticated and public intake contracts, identity checks, request state and account/token lifecycle.
- Backend OrderManagement/Consumer: orders and financial history, order-address snapshots, carts, search history and reconciliation.
- Consumer: public request page, BFF endpoint/proxy, schemas and status/errors.
- Mobile: account settings, deletion submission, confirmation/status UX and policy links.
- Vendor: policy visibility, vendor-owner closure/transfer, staff membership cleanup, and safe store/membership handling.
- Brain: the CB-02 plan/analysis, parent readiness story and Active Context.

## Proposed implementation design (technical proposals constrained by approved policy)

- Keep the Backend as the lifecycle authority. Use an idempotent request state machine with preflight/blockers, ready-to-confirm, seven-day grace, cancelled, processing, held/partial, retryable-failure and completed states; names/storage are implementation choices.
- A beta user who cannot access the registered phone goes through manual platform-owner-approved recovery: ownership proof, verify replacement phone by OTP, record approval and audit; then perform normal fresh-OTP deletion. There is no automated OTP bypass.
- Do not start grace or suspend access until blockers are cleared, then require fresh registered-phone OTP plus explicit confirmation. Revoke all server sessions/tokens and device tokens at confirmation. Cancellation still requires fresh OTP. Informational SMS is outbox-driven and non-blocking after the state transition; use the approved 5m/30m/2h/24h retry schedule, alert on exhaustion and stop at phone-removal deadline.
- Use an hourly idempotent processor. Emit no-PII operational states and day-14 warning/day-21 high/day-27 critical alerts; review any day-30 breach as an incident. Email admins for exhaustion; add WhatsApp only for critical. Include restricted monitoring and authorized retry/resume dashboard in initial scope.
- Preserve approved financial/vendor fields and sever deleted-account links. A possible anonymized non-loginable tombstone may satisfy restrictive actor FKs; keep it distinct from immutable six-year admin audit and the protected deletion register. Security/legal review its linkability and retention before implementation.
- Keep a six-year append-only audit of immutable internal actor IDs, non-identifying request refs, action/time/state, structured reasons and approvals; exclude direct personal details, OTP/secrets; correct only by a new entry. Keep minimal replay refs in a separate restricted deletion register. Restore in isolation; replay and verify deletion before traffic. Expire replay refs only after all pre-deletion backups age out and replay is proven.
- Holds remain narrow and personally platform-owner-approved with review dates. Process unaffected targets, audit overrides and resume on release. Continue the quarterly owner and restore/replay reviews as policy only; no scheduler or completed review is implied.
- Preserve cart/search TTL during grace (seven-day cart; 30-day search), prevent reads/refreshes while suspended and restore only extant keys on cancellation. Clear remaining keys after grace. Same-phone new registration requires a valid beta invite and a new identity with no prior history.

## Proposed execution sequence, owners and dependencies

- **CB-02A — data inventory and lifecycle contract (Backend leads; Vendor, Consumer, Mobile and user/privacy owner review):** policy/lifecycle contract finalized locally; operational readiness remains open. The [CB-02A contract](TASK-closed-beta-cb-02a-data-inventory-lifecycle-contract.md) records approved decisions, observed source fields/stores, proposed technical mapping and remaining evidence; mapped absence/presence claims are limited to the inspected local source. Obtain legal/accounting review and provider evidence before irreversible code. **Acceptance test:** reviewed matrix covers all account/data categories and has owner, deadline, test evidence and exception per row; account-type/blocker table includes buyers, vendor owners, staff and platform admins; the subject-free audit, restricted actor accountability and protected restore register are separated and reviewed.
- **CB-02B — Backend blocker and account lifecycle (Backend + Vendor/Tenancy and OrderManagement):** depends on CB-02A and CB-03 auth safety. Implement per-role readiness blockers, platform-owner-approved store transfer/closure with fresh OTP from both parties, one-store-per-vendor, last-admin replacement/closure, final confirmation lockout, seven-day grace/cancel, permanent anonymization, membership cleanup and uniqueness handling. **Acceptance tests:** synthetic cases for each role, active order/refund/dispute, owner transfer/closure, last-admin replace/close, and audited exception; grace cannot start before blockers clear; final confirmation suspends all access; cancel restores only unexpired data; no prior history attaches to a later same-phone account.
- **CB-02C — phone OTP, SMS outbox and external request contracts (Backend + Consumer; Mobile client parity):** depends on CB-02A/02B, CB-03 provider/auth readiness and CB-05 hosted provider evidence. Require fresh OTP even for logged-in users; explicit confirm/cancel; throttling and account-enumeration resistance. Send idempotent informational SMS on final confirmation, cancellation and completion; failures do not block confirmed transitions or extend anonymization. Support the approved manual beta phone-recovery route without OTP bypass. **Acceptance tests:** logged-in and unauthenticated requests, verified/mismatched/expired/replayed OTP, outage without bypass, replacement-phone OTP/ownership audit, throttle limits, neutral responses, duplicate submits, exact 5m/30m/2h/24h retry exhaustion, alerting and stop-before-phone-removal; no raw OTP, destination or account fields in logs.
- **CB-02D — cross-store deletion, retention and restore protection (Backend + authorized service owners):** depends on CB-02A/02B/02C and CB-05. Remove/anonymize profile, saved addresses/GPS, photos/object storage, credentials, carts, searches, device tokens and memberships; preserve only the approved transaction/vendor records; maintain a six-year append-only restricted admin audit and a separate protected deletion register with minimal replay refs and no raw phone/email. **Acceptance tests:** synthetic record inventory pre/post, exact field snapshots, 30-day deadlines, 7-day grace, 30-day cart cap/7-day current TTL, 30-day search and manual clear, normal TTL during grace, hold scope/review/release, retry/resume, isolated backup restore/replay verification, no permanent restoration and no PII in logs.
- **CB-02E — native, external web and vendor policy surfaces (Mobile + Consumer + Vendor):** depends on the Backend contract from CB-02B/02C and producer/consumer schema parity; no Play release work. Build native settings and public web paths, truthful status/retention/hold copy, public privacy policy and restricted monitoring/retry/resume dashboard (recommended owner: Vendor UI over Backend admin APIs). **Acceptance tests:** native request/status navigation; external route accessible without app/login but requires registered-phone OTP; both clients show canonical states/errors; privacy links resolve; vendor policies distinguish owner transfer/closure and staff membership handling.
- **CB-02F — readiness proof and owner sign-off (Backend, Consumer, Mobile, Vendor + user/privacy owner):** depends on CB-02A–E, CB-05 evidence and prelaunch legal/accounting review. **Acceptance tests:** full synthetic end-to-end account lifecycle for each supported role; all acceptance criteria map to evidence; no test deletes a real account; provider/restore/log evidence is attached; owner signs quarterly review procedure and the documented failure/hold runbook. CB-07 remains blocked until this gate passes.

CB-08 remains a later Play distribution gate. No Play Console, AAB, signing, submission or track work is part of CB-02. CB-07 integrated beta acceptance remains blocked until CB-02F and its other dependencies pass.

## Acceptance criteria

### Request intake and identity

- Buyer self-service is reachable in the authenticated native app and through an external web resource. Vendor-owner requests are supported after business closure/transfer, staff accounts clean up memberships, and platform-administrator accounts use the controlled platform process.
- Every request requires a fresh OTP sent to the registered phone, even for a logged-in user, followed by an explicit confirmation. Phone-only form input is never proof. Attempts are throttled; wrong, expired, replayed and mismatched challenges fail safely; unauthenticated responses do not enumerate accounts.
- Active orders, unresolved refunds/disputes, vendor closure/transfer and last-admin replacement/closure are resolved before final confirmation. A request with blockers stays in a non-destructive preflight state. Only after blockers clear and fresh OTP plus explicit confirmation succeed does the system suspend access, revoke every session/token/device push credential and start the seven-day grace.
- A cancellation during grace requires a new fresh registered-phone OTP. Informational SMS is attempted for final confirmation, cancellation and completion with idempotent retries at 5 minutes, 30 minutes, 2 hours and 24 hours; failure never blocks an OTP-confirmed transition or extends the deadline, admins are alerted on exhaustion, and sending stops when the phone is removed. User-facing status is truthful; no event claims processing/completion while required work is incomplete.
- Duplicate requests, OTP resends, SMS retries and processing retries do not duplicate state transitions or harmful effects. Request state is accessible through safe authenticated/OTP-backed status flows.

### Data lifecycle and exceptions

- A reviewed inventory covers each account type, direct/pseudonymous identifier, storage/provider, owner, purpose, retention clock, delete/anonymize action, evidence and exception.
- After seven-day grace, permanently anonymize direct personal information by 30 days from final confirmation; retain necessary transaction/invoice IDs, product names/SKUs/quantities, prices/discounts/totals, taxes/fees, payment method/COD status, refunds, fulfillment/timestamps and required vendor business IDs under CB-01’s six-year schedule; remove phone by day 30 after the approved informational-SMS retries stop, even if delivery failed. Remove personal/profile photos and their derivative/storage copies, saved addresses/GPS, credentials, carts, searches, device tokens and memberships. Store/product business assets follow approved vendor transfer or closure handling rather than automatic deletion. Saved items are deleted as part of account deletion; during grace they remain inaccessible and can return only on cancellation before deletion.
- Remove buyer phone/email and recipient name/phone/address/GPS/instructions/notes; sever buyer-account links and use “Deleted customer.” Preserve necessary order/invoice IDs, product names/SKUs/quantities, price/discount/total, tax/fees, payment/COD status, refunds, fulfillment/timestamps and required vendor business IDs under the six-year CB-01 policy. Legally required identifiers are restricted exceptions only after review. Use generic labels such as “Deleted customer.” Never wholesale-delete required transactions or retain blanket address/PII without written field-level approval.
- The seven-day cart TTL remains under the 30-day maximum. Search-history TTL becomes 30 days and supports manual clear. Both continue ordinary expiry during grace; only unexpired data may return on cancellation. On final deletion, clear remaining keys. Device tokens are removed on logout/invalidation and all remaining tokens are revoked at final confirmation.
- A completed deletion releases the phone for a genuinely new account only after completion and the approved notification retry attempts; an informational-SMS failure never extends the day-30 deadline. A valid beta invitation remains required, and no order, profile, cart, search, saved item, membership or other old history is restored to or associated with the new account.
- App/access logs retain no PII, OTPs, tokens, phone, raw address or account link. The source-identified full-header/OAuth-token logging is remediated and verified before real-user processing; historic deployed log contents/cleanup require authorized evidence and are not assumed.
- Keep a restricted six-year append-only admin audit with immutable internal actor IDs, non-identifying request refs, action/time/state, structured reasons and approval refs; exclude direct personal details, OTPs/secrets, and append corrections as new entries. Audit recovery, override, hold, transfer, retry/resume, grace reactivation and restore replay. Keep a separate protected deletion register with minimum replay refs and no raw phone/email; isolate restores until replay and verification pass.
- Legal holds are narrow, justified, personally approved by the user/platform owner, have a review date, preserve only the approved data, and release into normal deletion. Backup restore must reapply completed deletions before data is made accessible; permanent deletion cannot be reversed.

### Client and policy truthfulness

- Mobile and external web show the same blocker, grace, cancellation, completion, retained-category and legal-hold states; they do not promise immediate erasure. Confirmation, cancellation and completion SMS are attempted through the durable notification path.
- Privacy policy is reachable publicly and inside Mobile and accurately lists collection, purpose, sharing/service providers, security, retention, deletion, exceptions, contact details and applicable rights after legal review.
- Vendor public policy link is not a `#` placeholder. Vendor closure/transfer, staff membership cleanup and last-admin replacement/tenant closure are represented and auditable. Platform-admin deletion follows a controlled procedure.
- An authorized administrator can retry/resume failed operations in the restricted dashboard with an audited reason. Check hourly, warn at day 14, raise high at day 21, critical at day 27 and review a day-30 miss as an incident. Retry failed jobs automatically, then immediately alert the owner on exhaustion; email admins for exhaustion and use email plus WhatsApp for critical alerts, all without PII in logs. The user/platform owner personally approves legal holds and narrow support exceptions. The owner has a quarterly compliance-review procedure documented; no scheduler/reminder is implied.

## Test and verification plan

- **Backend:** feature tests for owner-only access, unverified/mismatched/replayed challenges, throttling, request idempotency, state transitions, failures/retries, token revocation, address removal, uniqueness preservation, transaction retention/anonymization, scoped holds, cart/search clearing and no cross-account effects. Use synthetic records only.
- **Consumer:** Bun route tests for public entry, CSRF/rate-limit contract, non-enumerating responses, BFF forwarding, envelope/schema parity, request reference and all state/error mappings. Verify the external page in a browser only after implementation and only against an authorized environment.
- **Mobile:** Bun/Jest unit tests for settings navigation and status/copy; native simulator verification for accessible request flow, authentication transition, API errors, status and policy-link access. No Play upload is needed for CB-02.
- **Vendor:** tests for the policy route, tenant/store transfer, membership authority, last-admin blocker and non-cascade preservation.
- **Data operations:** synthetic integration tests across DB and Redis; backup/restore replay using isolated test artifacts, not production backups. Verify no OTP/token/PII in application logs from synthetic requests.
- **Hosted gate:** only after explicit provider access, capture deployed SHA and sanitized non-mutating contract/evidence. No real account deletion or live-user data inspection during verification.

## Remaining evidence/questions for review

1. Which legal/accounting reviewer approves the field-by-field six-year record matrix and any restricted identifier exception?
2. Which SMS/hosting/storage/log/backup providers are deployed, what delivery/retention evidence do they expose, and what event is recorded for each informational SMS attempt? Retries and non-blocking behavior are already approved.
3. Who operates the restricted status dashboard and deletion register, and which admin email/critical WhatsApp destination is provisioned through CB-09?
4. What exact evidence clears vendor transfer/closure, and what controlled workflow proves last-admin replacement or tenant closure?
5. Do deployed stores contain personal media, product/store assets, push tokens, support conversations or exports not present in the inspected source? Which owner supplies sanitized evidence?
6. Does the anonymized tombstone/actor-FK strategy sever account links while retaining approved financial records and allowing a genuinely new same-phone invited account? Legal/security must approve it before code.
7. How will the quarterly owner review and quarterly isolated restore/replay test be evidenced? Policy is approved; no schedule/test has occurred.

## Side effects

Deletion can alter login uniqueness, memberships, orders, address snapshots, Redis keys, support history, logs and backup-restoration behavior. It must not break order reconciliation, COD refunds, delivery evidence, seller accounting or tenant/store continuity. Real-user deletion, provider configuration, deployments and Play actions remain outside this draft.

## Verification steps

- Review this plan with the user and assign the open decisions and CB-02A-F owners.
- Re-resolve every sibling and reconcile its exact candidate/deployed source before any code work.
- Complete CB-02A with legal/accounting review and a field-by-field data matrix before implementing destructive lifecycle operations.
- At the Verification Gate, map every acceptance criterion to synthetic test output and authorized runtime/provider evidence; block completion on unverified mandatory data stores or access paths.
- Keep these local planning updates uncommitted until review approval.
