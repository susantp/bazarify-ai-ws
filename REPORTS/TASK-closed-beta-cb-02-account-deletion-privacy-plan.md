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
4. **Data outcomes:** anonymize name; remove phone after final SMS; remove email, photos/storage copies, saved addresses/GPS, credentials, carts, searches, device tokens and memberships. Anonymize order recipient details unless required. Preserve necessary vendor business/financial records, order items/quantities, taxes, amounts, invoices, refunds, delivery fees and payment status under CB-01's six-year policy and exceptions. Use generic labels such as “Deleted customer.” Release the phone for a new account only after deletion completes; beta invite is still required. Never reconnect the new account to prior history.
5. **Grace and ordinary retention:** retain the current seven-day cart expiry within the 30-day maximum. Search history is retained 30 days and can be cleared manually. Saved items stay until removed or account deletion. Remove device tokens on device logout/invalidation. Data is inaccessible during grace while normal expiry continues; cancellation restores only unexpired items. Purge remaining personal data after grace.
6. **Holds, audit and operations:** user/platform owner personally approves narrow justified legal holds and sets review dates. Keep minimal non-identifying deletion-audit evidence six years; audit every admin exception. Retry automatically and alert failures; authorized admins can retry/resume; alert the owner before the 30-day deadline. No PII in logs. Permanent deletion survives backup restoration and is reapplied after a restore. Owner compliance review is quarterly as a policy requirement; no reminder or review has been scheduled. Obtain legal review before launch.

## Remaining evidence and policy gaps

- Confirm registered, verified phone and SMS provider coverage for every account type, recovery for accounts without a usable factor, and what provider event counts as “SMS sent.”
- Decide the controlled fallback if the completion SMS cannot be sent before the 30-day anonymization deadline. Keep the phone only for the final SMS, outside general account data, and do not extend the deadline silently.
- Legal/accounting review must map each retained order, vendor and financial field to the six-year rule and identify applicable local/accounting exceptions. This is not blanket permission to keep full recipient addresses.
- Provider retention and deletion evidence is still unknown for database, Redis, object storage/photos, logs, SMS/email/WhatsApp, exports, analytics/monitoring and backups. Deployed SHAs remain unknown.
- Decide retention/access for administrator identities in exception-audit records. The six-year deletion audit must remain non-identifying; the detailed admin accountability trail may have a different justified, access-controlled schedule.
- Define the store closure/transfer evidence required to clear a vendor-owner blocker and the supported way to replace a tenant's last administrator.
- Agree the precise lead time and alert recipient for pre-deadline processing/SMS failures. The requirement to alert before day 30 is fixed; the operational threshold is not.

## Root cause analysis

There is no authoritative Backend deletion/request lifecycle. The current web response claims success after format-only phone validation, and the native entry has no request screen. Existing data is split across independent durable and ephemeral stores, and a user soft delete does not perform the approved data lifecycle. Without one server-owned workflow, clients cannot reliably report status or prove that requests, exceptions and downstream copies were handled.

## Affected modules

- Backend AuthManagement: authenticated and public intake contracts, identity checks, request state and account/token lifecycle.
- Backend OrderManagement/Consumer: orders and financial history, order-address snapshots, carts, search history and reconciliation.
- Consumer: public request page, BFF endpoint/proxy, schemas and status/errors.
- Mobile: account settings, deletion submission, confirmation/status UX and policy links.
- Vendor: policy visibility, vendor-owner closure/transfer, staff membership cleanup, and safe store/membership handling.
- Brain: the CB-02 plan/analysis, parent readiness story and Active Context.

## Proposed implementation design (not additional product decisions)

- Use a Backend-owned state machine with separate pending-request, blocker, ready-to-confirm, seven-day grace, cancelled, processing, held/partial, retryable-failure and completed states. Exact enum/schema names are implementation choices.
- Proposed two-stage flow: the user can submit an intent and resolve blockers while their account remains usable. A fresh registered-phone OTP is required before exposing account-specific blocker/status details. If blockers remain, that proof does not suspend access or start grace. Once all blockers clear, require a fresh registered-phone OTP again plus explicit final confirmation. Only then suspend access/revoke credentials and start the seven-day grace. This avoids locking the buyer out before active orders/refunds can be resolved. No data destruction starts during grace; data is inaccessible and ordinary TTLs continue. Cancellation requires another fresh OTP and restores only still-unexpired data.
- After grace, run idempotent irreversible processing, with an alert before day 30. Process unaffected data while scoped holds retain only their authorized minimum. If a hold prevents a specific required outcome, expose the reason through a safe status path and keep a review date; do not treat a broad account freeze as the default.
- Proposed restore design keeps two artifacts separate: (a) six-year non-identifying audit evidence with no phone/email/account UUID or joinable subject mapping; (b) a restricted, short-lived pseudonymous suppression key used only to stop pre-deletion backups from resurrecting data. Expire suppression after every backup capable of containing pre-deletion data has passed its 30-day lifetime and restore replay is verified. Never retain the joinable mapping in the six-year audit.
- Use a durable SMS outbox with event idempotency, encrypted destination and no phone/OTP in logs. Retry transient delivery failures automatically, alert the owner before the 30-day deadline, and allow authorized retry/resume with an audited reason. Keep the phone only until the final SMS path finishes. The fallback when the provider cannot send before deadline remains a decision gap.
- Keep the current seven-day cart TTL; clear the user's cart after grace. Change user-linked search history from 180 days to the approved 30 days and expose manual clear. During grace both are inaccessible; if cancelled, only keys whose normal TTL remains are restored.
- Use separate retention controls for detailed admin-exception accountability and non-identifying deletion proof. User/platform owner approval, reason code, actor, timestamp, affected scope and review dates are access-controlled; minimum PII and retention still require legal/security review.
- Store closure/transfer, staff membership cleanup, last-admin replacement/tenant closure and platform-admin deletion use explicit type-specific blocker checks. Bazarify support exceptions do not bypass OTP, cross-account ownership checks or audit; the authenticated platform owner approves any justified exception.

## Proposed execution sequence, owners and dependencies

- **CB-02A — data inventory and lifecycle contract (Backend leads; Vendor, Consumer, Mobile and user/privacy owner review):** first. Map account types, identifiers, processors, all six policy requirements, blocker transitions, legal fields, audit/restore artifacts and SMS failure paths. Complete legal/accounting review before irreversible code. **Acceptance test:** reviewed matrix covers all account/data categories and has owner, deadline, test evidence and exception per row; account-type/blocker table includes buyers, vendor owners, staff and platform admins; no PII audit/restore contradiction remains.
- **CB-02B — Backend blocker and account lifecycle (Backend + Vendor/Tenancy and OrderManagement):** depends on CB-02A and CB-03 auth safety. Implement per-role readiness blockers, store transfer/closure and last-admin replacement, final confirmation lockout, seven-day grace/cancel, permanent anonymization, membership cleanup and uniqueness handling. **Acceptance tests:** synthetic cases for each role, active order/refund/dispute, owner transfer/closure, last-admin replace/close, and audited exception; grace cannot start before blockers clear; final confirmation suspends all access; cancel restores only unexpired data; no prior history attaches to a later same-phone account.
- **CB-02C — phone OTP, SMS outbox and external request contracts (Backend + Consumer; Mobile client parity):** depends on CB-02A/02B, CB-03 provider/auth readiness and CB-05 hosted provider evidence. Require fresh OTP even for logged-in users; explicit confirm/cancel; throttling and account-enumeration resistance. Send idempotent SMS on final confirmation, cancellation and completion. **Acceptance tests:** logged-in and unauthenticated requests, verified/mismatched/expired/replayed OTP, throttle limits, neutral responses, duplicate submits, SMS retries/failure alerts, cancellation and completion events; no raw OTP, destination or account fields in logs.
- **CB-02D — cross-store deletion, retention and restore protection (Backend + authorized service owners):** depends on CB-02A/02B/02C and CB-05. Remove/anonymize profile, saved addresses/GPS, photos/object storage, credentials, carts, searches, device tokens and memberships; preserve only the approved transaction/vendor records; maintain separate six-year non-identifying audit and short-lived restore suppression. **Acceptance tests:** synthetic record inventory pre/post, exact field snapshots, 30-day deadlines, 7-day grace, 30-day cart cap/7-day current TTL, 30-day search and manual clear, normal TTL during grace, hold scope/review/release, retry/resume, backup restore replay and no PII in logs.
- **CB-02E — native, external web and vendor policy surfaces (Mobile + Consumer + Vendor):** depends on the Backend contract from CB-02B/02C and producer/consumer schema parity; no Play release work. Build native settings and public web paths, truthful status/retention/hold copy, and public privacy policy. **Acceptance tests:** native request/status navigation; external route accessible without app/login but requires registered-phone OTP; both clients show canonical states/errors; privacy links resolve; vendor policies distinguish owner transfer/closure and staff membership handling.
- **CB-02F — readiness proof and owner sign-off (Backend, Consumer, Mobile, Vendor + user/privacy owner):** depends on CB-02A–E, CB-05 evidence and prelaunch legal/accounting review. **Acceptance tests:** full synthetic end-to-end account lifecycle for each supported role; all acceptance criteria map to evidence; no test deletes a real account; provider/restore/log evidence is attached; owner signs quarterly review procedure and the documented failure/hold runbook. CB-07 remains blocked until this gate passes.

CB-08 remains a later Play distribution gate. No Play Console, AAB, signing, submission or track work is part of CB-02. CB-07 integrated beta acceptance remains blocked until CB-02F and its other dependencies pass.

## Acceptance criteria

### Request intake and identity

- Buyer self-service is reachable in the authenticated native app and through an external web resource. Vendor-owner requests are supported after business closure/transfer, staff accounts clean up memberships, and platform-administrator accounts use the controlled platform process.
- Every request requires a fresh OTP sent to the registered phone, even for a logged-in user, followed by an explicit confirmation. Phone-only form input is never proof. Attempts are throttled; wrong, expired, replayed and mismatched challenges fail safely; unauthenticated responses do not enumerate accounts.
- Active orders, unresolved refunds/disputes, vendor closure/transfer and last-admin replacement/closure are resolved before final confirmation. A request with blockers stays in a non-destructive preflight state. Only after blockers clear and fresh OTP plus explicit confirmation succeed does the system suspend access, revoke every session/token/device push credential and start the seven-day grace.
- A cancellation during grace requires a new fresh registered-phone OTP. SMS is sent for final confirmation, cancellation and completion with idempotent event handling. User-facing status is truthful; no event claims processing/completion while required work is incomplete.
- Duplicate requests, OTP resends, SMS retries and processing retries do not duplicate state transitions or harmful effects. Request state is accessible through safe authenticated/OTP-backed status flows.

### Data lifecycle and exceptions

- A reviewed inventory covers each account type, direct/pseudonymous identifier, storage/provider, owner, purpose, retention clock, delete/anonymize action, evidence and exception.
- After seven-day grace, permanently anonymize name/email and other direct personal information by 30 days from final confirmation; remove phone only after the final SMS. Remove personal/profile photos and their derivative/storage copies, saved addresses/GPS, credentials, carts, searches, device tokens and memberships. Store/product business assets follow approved vendor transfer or closure handling rather than automatic deletion. Saved items are deleted as part of account deletion; during grace they remain inaccessible and can return only on cancellation before deletion.
- Order recipient details are anonymized unless the approved legal/financial record requires them. Preserve necessary vendor business/financial records, line items/quantities, tax, amounts, invoices, refund, delivery fee and payment-status evidence under the six-year CB-01 policy and scoped legal exceptions. Use generic labels such as “Deleted customer.” Never wholesale-delete required transactions or retain blanket address/PII without written field-level approval.
- The seven-day cart TTL remains under the 30-day maximum. Search-history TTL becomes 30 days and supports manual clear. Both continue ordinary expiry during grace; only unexpired data may return on cancellation. On final deletion, clear remaining keys. Device tokens are removed on logout/invalidation and all remaining tokens are revoked at final confirmation.
- A completed deletion releases the phone for a genuinely new account only after the final SMS and completion. A valid beta invitation remains required, and no order, profile, cart, search, saved item, membership or other old history is restored to or associated with the new account.
- App/access logs retain no PII, OTPs, tokens, phone, raw address or account link. The source-identified full-header/OAuth-token logging is remediated and verified before real-user processing; historic deployed log contents/cleanup require authorized evidence and are not assumed.
- Keep minimal non-identifying deletion audit evidence for six years. Audit every administrator exception. Any short-lived pseudonymous restore-suppression artifact is separate, access-controlled and purged after every pre-deletion backup has expired and restore replay has been verified; it must not be joinable to the six-year audit.
- Legal holds are narrow, justified, personally approved by the user/platform owner, have a review date, preserve only the approved data, and release into normal deletion. Backup restore must reapply completed deletions before data is made accessible; permanent deletion cannot be reversed.

### Client and policy truthfulness

- Mobile and external web show the same blocker, grace, cancellation, completion, retained-category and legal-hold states; they do not promise immediate erasure. Confirmation, cancellation and completion SMS are attempted through the durable notification path.
- Privacy policy is reachable publicly and inside Mobile and accurately lists collection, purpose, sharing/service providers, security, retention, deletion, exceptions, contact details and applicable rights after legal review.
- Vendor public policy link is not a `#` placeholder. Vendor closure/transfer, staff membership cleanup and last-admin replacement/tenant closure are represented and auditable. Platform-admin deletion follows a controlled procedure.
- An authorized administrator can retry/resume failed operations with an audited reason. Automated retry and a pre-deadline alert operate without PII in logs. The user/platform owner personally approves legal holds and narrow support exceptions. The owner has a quarterly compliance-review procedure documented; no scheduler/reminder is implied.

## Test and verification plan

- **Backend:** feature tests for owner-only access, unverified/mismatched/replayed challenges, throttling, request idempotency, state transitions, failures/retries, token revocation, address removal, uniqueness preservation, transaction retention/anonymization, scoped holds, cart/search clearing and no cross-account effects. Use synthetic records only.
- **Consumer:** Bun route tests for public entry, CSRF/rate-limit contract, non-enumerating responses, BFF forwarding, envelope/schema parity, request reference and all state/error mappings. Verify the external page in a browser only after implementation and only against an authorized environment.
- **Mobile:** Bun/Jest unit tests for settings navigation and status/copy; native simulator verification for accessible request flow, authentication transition, API errors, status and policy-link access. No Play upload is needed for CB-02.
- **Vendor:** tests for the policy route, tenant/store transfer, membership authority, last-admin blocker and non-cascade preservation.
- **Data operations:** synthetic integration tests across DB and Redis; backup/restore replay using isolated test artifacts, not production backups. Verify no OTP/token/PII in application logs from synthetic requests.
- **Hosted gate:** only after explicit provider access, capture deployed SHA and sanitized non-mutating contract/evidence. No real account deletion or live-user data inspection during verification.

## Open questions for review

1. Which supported path recovers accounts without a verified registered phone while preserving mandatory OTP proof, and which SMS delivery status counts as successful?
2. If the final SMS cannot be sent before day 30, what approved fallback satisfies the requirement while removing the phone on time? The plan proposes retries, owner alert and a controlled provider/fallback path but does not invent one.
3. Which precise order-recipient/address fields are necessary under Nepal law and vendor accounting, and who records the field-level legal/accounting sign-off?
4. How long may the restricted admin-identity exception audit retain actor identity, separate from the six-year non-identifying deletion audit and the 90-day access-log schedule?
5. What provider evidence is available for SMS, hosting, Redis, object storage, support channels, logs and backups, including restore suppression? Deployed configuration remains unverified.
6. What closure/transfer artifact clears vendor-owner blockers, and who can approve and operate last-admin replacement or tenant closure?
7. What lead time and escalation destination should be used for the required pre-day-30 deadline alert?
8. Who completes the prelaunch legal/accounting review and how is the quarterly owner review recorded? No review or reminder has been scheduled.

## Side effects

Deletion can alter login uniqueness, memberships, orders, address snapshots, Redis keys, support history, logs and backup-restoration behavior. It must not break order reconciliation, COD refunds, delivery evidence, seller accounting or tenant/store continuity. Real-user deletion, provider configuration, deployments and Play actions remain outside this draft.

## Verification steps

- Review this plan with the user and assign the open decisions and CB-02A-F owners.
- Re-resolve every sibling and reconcile its exact candidate/deployed source before any code work.
- Complete CB-02A with legal/accounting review and a field-by-field data matrix before implementing destructive lifecycle operations.
- At the Verification Gate, map every acceptance criterion to synthetic test output and authorized runtime/provider evidence; block completion on unverified mandatory data stores or access paths.
- Keep this draft uncommitted until review approval.
